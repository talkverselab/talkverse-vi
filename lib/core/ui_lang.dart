import 'dart:convert';
import 'dart:io';
import 'dart:ui' show Locale;

import 'package:flutter/foundation.dart';
import 'package:http/http.dart' as http;
import 'package:path_provider/path_provider.dart';
import 'package:shared_preferences/shared_preferences.dart';

import '../services/script_sync.dart';
import 'embed_env.dart';

/// 화면 언어(설명 언어) — 출시 43개국에서 쓰는 말 가운데 고른다(사용자 지시 2026-12-03).
/// + 사용자 12-13 추가 8개(간체 중국어·러시아어·튀르키예어·폴란드어·헝가리어·그리스어·아랍어·페르시아어, 한국어앱과 같은 목록).
/// 처음 로그인할 때 고르고 프로필에서 바꾼다. 원문은 한국어이고, 번역 묶음 `i18n/<코드>.json` 이
/// 「한국어 문장 → 그 언어 문장」 표다. 묶음은 서버 원고(ScriptSync)로도 받아 빌드 없이 고칠 수 있다.
/// 묶음에 없는 문장은 한국어 그대로 나온다.
class UiLang {
  UiLang._();

  /// (코드, 그 언어로 쓴 이름, 한국어 이름)
  static const langs = <(String, String, String)>[
    ('ko', '한국어', '한국어'),
    ('en', 'English', '영어'),
    ('ja', '日本語', '일본어'),
    ('zh-Hant', '繁體中文', '중국어 번체'),
    ('th', 'ไทย', '태국어'),
    ('id', 'Bahasa Indonesia', '인도네시아어'),
    ('ms', 'Bahasa Melayu', '말레이어'),
    ('fil', 'Filipino', '필리핀어'),
    ('my', 'မြန်မာ', '미얀마어'),
    ('km', 'ខ្មែរ', '크메르어'),
    ('lo', 'ລາວ', '라오어'),
    ('hi', 'हिन्दी', '힌디어'),
    ('uz', 'Oʻzbekcha', '우즈베크어'),
    ('kk', 'Қазақша', '카자흐어'),
    ('mn', 'Монгол', '몽골어'),
    ('es', 'Español', '스페인어'),
    ('pt', 'Português', '포르투갈어'),
    ('de', 'Deutsch', '독일어'),
    ('fr', 'Français', '프랑스어'),
    ('it', 'Italiano', '이탈리아어'),
    ('nl', 'Nederlands', '네덜란드어'),
    ('zh-Hans', '简体中文', '중국어 간체'),
    ('ru', 'Русский', '러시아어'),
    ('tr', 'Türkçe', '튀르키예어'),
    ('pl', 'Polski', '폴란드어'),
    ('hu', 'Magyar', '헝가리어'),
    ('el', 'Ελληνικά', '그리스어'),
    ('ar', 'العربية', '아랍어'),
    ('fa', 'فارسی', '페르시아어'),
  ];

  /// 오른쪽에서 왼쪽으로 쓰는 말(아랍어·페르시아어) — 앱 틀(MaterialApp.builder)이 화면 전체를 RTL 로 그린다.
  static bool isRtl(String c) => c == 'ar' || c == 'fa';
  static bool get rtl => isRtl(code);

  static String code = 'ko';
  static bool chosen = false;

  /// 바뀌면 앱 전체를 다시 그린다(main.dart 가 듣는다).
  static final ValueNotifier<String> notifier = ValueNotifier<String>('ko');

  /// 뜻풀이 묶음을 받아 다시 읽을 때마다 오른다 — 이미 떠 있는 화면(홈)이 듣고 다시 그린다.
  static final ValueNotifier<int> contentRev = ValueNotifier<int>(0);

  static final _key = pk('ui_lang');
  static Map<String, String> _s = const {};
  static List<(RegExp, RegExp, String)> _t = const []; // 틀 — 빈칸을 짧게 잡는 식, 길게 잡는 식(「{0} · {1}단계」의 제목 안에도 「 · 」가 있다)
  static Map<String, String> _c = const {}; // 화면 문구와 한국어가 겹치는 낱말 뜻(「이」= Teeth / this, 「번」= No. / time)
  static final Map<String, String> _memo = {};
  static final _hangul = RegExp('[가-힣]');
  static final _lead = RegExp(r'^([^\p{L}\p{N}]+)(\p{L}[\s\S]*)$', unicode: true);

  // 앞에 그림 글자·기호와 빈칸이 붙은 글(「💡 「…」 질문」「☕ 5번 테이블」) — 뒤가 숫자·따옴표로 시작해도 뗀다
  static final _mark = RegExp(r'^([^\p{L}\p{N}\s]+\s+)(\S[\s\S]*)$', unicode: true);

  /// 남김없이 옮겨지는 것만 — 표에 있거나, 앞 기호를 떼면 있거나, 틀의 빈칸이 모두 옮겨지는 글. 아니면 null.
  /// 「💡 chuyện = 일」이 「{0}일」 틀에, 「별점 다섯 개」가 든 제목이 「{0}개」 틀에 먼저 걸려 깨지던 것(2026-12-26).
  static String? _whole(String ko, [int depth = 0]) {
    if (!_hangul.hasMatch(ko)) return ko;
    final hit = _s[ko];
    if (hit != null) return hit;
    final t = ko.trim();
    if (t.length != ko.length) {
      final r = _whole(t, depth);
      return r == null ? null : ko.replaceFirst(t, r);
    }
    final mark = _mark.firstMatch(ko) ?? _lead.firstMatch(ko);
    final bare = mark == null ? null : _s[mark[2]!];
    if (bare != null) return '${mark![1]}$bare';
    if (depth > 2) return null;
    for (final (re, greedy, tpl) in _t) {
      for (final x in [re, greedy]) {
        final m = x.firstMatch(ko);
        if (m == null) break; // 한쪽이 안 맞으면 다른 쪽도 안 맞는다
        final parts = [for (var i = 1; i <= m.groupCount; i++) _whole(m[i]!, depth + 1)];
        if (parts.contains(null)) continue;
        return tpl.replaceAllMapped(_slot, (s) => parts[int.parse(s[1]!)] ?? '');
      }
    }
    if (mark != null) {
      final r = _whole(mark[2]!, depth + 1);
      if (r != null) return '${mark[1]}$r';
    }
    return null;
  }

  static final _slot = RegExp('\u0001(\\d+)\u0002');

  static String nameOf(String c) => langs.firstWhere((l) => l.$1 == c, orElse: () => langs.first).$2;

  static Future<void> init() async {
    final p = await SharedPreferences.getInstance();
    var c = p.getString(_key);
    if (c == 'zh') c = 'zh-Hans'; // 옛 「中文」(간체) 값 → 간체(12-13 간체가 생김)
    chosen = c != null;
    // 아직 안 골랐으면 기기 언어로 짐작해 둔다 — 첫 실행의 내려받기 화면이 언어 고르기보다 먼저 나온다(12-25).
    // chosen 은 false 그대로라 고르기 화면은 나온다.
    final use = c ?? guess();
    if (langs.any((l) => l.$1 == use)) {
      code = use;
      await _load();
    }
    notifier.value = code;
  }

  /// 기기 언어에서 짐작한 첫 제안.
  static String guess([Locale? device]) {
    final l = device ?? PlatformDispatcher.instance.locale;
    // 중국어: 간체(글자 표시 Hans, 또는 본토·싱가포르·말레이시아) / 번체(대만·홍콩·마카오)
    if (l.languageCode == 'zh') {
      return (l.scriptCode == 'Hans' || (l.scriptCode == null && const {'CN', 'SG', 'MY'}.contains(l.countryCode))) ? 'zh-Hans' : 'zh-Hant';
    }
    if (l.languageCode == 'tl') return 'fil';
    return langs.any((x) => x.$1 == l.languageCode) ? l.languageCode : 'en';
  }

  static Future<void> set(String c) async {
    code = c;
    chosen = true;
    final p = await SharedPreferences.getInstance();
    await p.setString(_key, c);
    await _load();
    notifier.value = c;
  }

  static Future<void> _load() => _load0();

  /// 서버 원고를 새로 받은 뒤 묶음을 다시 읽는다(기기에 있는 것만 — 인터넷 없음).
  static Future<void> reload() async {
    await _load0(fetch: false);
    contentRev.value++;
  }

  static int _loadNo = 0, _appliedNo = 0; // 겹쳐 읽을 때 늦게 끝난 옛 읽기가 새것을 덮지 않게

  /// 다 읽은 뒤 한 번에 바꾼다 — 떠 있는 화면이 읽는 사이 한국어로 깜박이지 않게.
  static Future<void> _load0({bool fetch = true}) async {
    final no = ++_loadNo;
    final code = UiLang.code;
    if (code == 'ko') {
      _appliedNo = no;
      _memo.clear();
      _s = const {};
      _t = const [];
      _c = const {};
      _content = false;
      return;
    }
    final cw = <String, String>{};
    final s = <String, String>{};
    final t = <(RegExp, RegExp, String)>[];
    final late = <(RegExp, RegExp, String)>[]; // 영어 뜻풀이의 틀 — 먼저 맞는 틀을 쓰므로 고른 언어 틀 뒤에 둔다
    // 화면 문구 묶음(앱 안 + 서버 원고) → 학습 자료 뜻풀이 묶음(기기에 받아 둔 것, 고른 언어 것만)
    final texts = <String>[];
    var enAt = -1;
    try {
      texts.add(await ScriptSync.instance.load('i18n/$code.json'));
    } catch (_) {}
    // 고른 언어의 뜻풀이가 아직 없으면 영어 뜻풀이라도 — 그 위에 고른 언어 것을 얹는다
    var content = false;
    for (final c in {'en', code}) {
      try {
        final f = await _contentFile(c);
        if (f.existsSync()) {
          final body = await f.readAsString();
          if (c == 'en' && code != 'en') enAt = texts.length;
          texts.add(body);
          content = true;
        }
      } catch (_) {}
    }
    for (final (at, text) in texts.indexed) {
      try {
        final j = json.decode(text) as Map<String, dynamic>;
        (j['s'] as Map<String, dynamic>? ?? const {}).forEach((k, v) {
          if (v is String && v.isNotEmpty) s[k] = v;
        });
        (j['c'] as Map<String, dynamic>? ?? const {}).forEach((k, v) {
          if (v is String && v.isNotEmpty) cw[k] = v;
        });
        for (final e in (j['t'] as List? ?? const [])) {
          final ko = e[0] as String, tr = e[1] as String;
          if (tr.isEmpty) continue;
          // 「{0}편 남음」 → ^(.+?)편 남음$
          final parts = ko.split(RegExp(r'\{\d+\}'));
          final order = RegExp(r'\{(\d+)\}').allMatches(ko).map((m) => m[1]!).toList();
          final body = parts.map(RegExp.escape);
          final re = RegExp('^${body.join('(.+?)')}\$', dotAll: true), greedy = RegExp('^${body.join('(.+)')}\$', dotAll: true);
          var out = tr;
          for (var i = 0; i < order.length; i++) {
            out = out.replaceAll('{${order[i]}}', '\u0001$i\u0002');
          }
          (at == enAt ? late : t).add((re, greedy, out));
        }
      } catch (_) {/* 묶음이 없으면 한국어 그대로 */}
    }
    if (no > _appliedNo && code == UiLang.code) {
      _appliedNo = no;
      _memo.clear();
      _s = s;
      _c = cw;
      _t = [...t, ...late];
      _content = content;
    }
    if (fetch) {
      if (code != 'en') _fetchContent('en').ignore();
      _fetchContent(code).ignore();
    }
  }

  /// 학습 자료 뜻풀이 묶음 — 언어마다 크므로(수만 문장) 고른 언어 것만, 서버 자리
  /// `script/<앱>/i18n_content/<코드>.json` 에서 받는다. 서버 파일이 바뀌면(ETag) 다시 받아 다음 화면부터 쓴다.
  static Future<File> _contentFile(String c) async =>
      File('${(await getApplicationSupportDirectory()).path}/${pk('i18n_content')}_$c.json');

  static Future<void> _fetchContent(String c) async {
    try {
      final p = await SharedPreferences.getInstance();
      final tagKey = pk('i18n_content_etag_$c');
      final f = await _contentFile(c);
      final r = await http.get(
        Uri.parse('https://auth.talkverse.uk/art/script/${Embed.code}/i18n_content/$c.json'),
        headers: {if (f.existsSync() && p.getString(tagKey) != null) 'If-None-Match': p.getString(tagKey)!},
      ).timeout(const Duration(seconds: 40));
      if (r.statusCode != 200) return;
      json.decode(utf8.decode(r.bodyBytes)); // 깨진 것은 쓰지 않는다
      await f.writeAsBytes(r.bodyBytes, flush: true);
      final tag = r.headers['etag'];
      if (tag != null) await p.setString(tagKey, tag);
      if (c == code || (c == 'en' && code != 'ko')) {
        await _load0(fetch: false);
        contentRev.value++;
      }
    } catch (_) {/* 없거나 끊기면 다음에 */}
  }

  static bool _content = false;
  static final _readingOnly = RegExp(r'''^[가-힣ㄱ-ㅎㅏ-ㅣ\s\d.,!?~…"'“”‘’()\-·/:]+$''');

  /// 화면에 그릴 글 — 번역하고, 번역 언어에서 한글만으로 된 글(한글 독음 등 번역이 없는 것)은 그리지 않는다.
  /// 뜻풀이 묶음을 받기 전에는 숨기지 않는다(빈 화면이 되지 않게).
  static String show(String ko) {
    final out = tr(ko);
    if (code != 'ko' && _content && out == ko && _hangul.hasMatch(ko) && _readingOnly.hasMatch(ko)) return '';
    return out;
  }

  /// 낱말 뜻(학습 자료)을 고른 화면 언어로 — 같은 한국어가 화면 문구에도 있으면 학습 자료 쪽 번역을 쓴다.
  static String trWord(String ko) => code == 'ko' ? ko : (_c[ko] ?? tr(ko));

  /// 한국어 문장을 고른 화면 언어로. 표에 없으면 그대로.
  static String tr(String ko) {
    if (code == 'ko' || ko.isEmpty || !_hangul.hasMatch(ko)) return ko;
    final hit = _s[ko];
    if (hit != null) return hit;
    final m = _memo[ko];
    if (m != null) return m;
    var out = ko;
    final trimmed = ko.trim();
    final h2 = trimmed.length != ko.length ? _s[trimmed] : null;
    final whole = h2 == null ? _whole(ko) : null;
    if (h2 != null) {
      out = ko.replaceFirst(trimmed, h2);
    } else if (whole != null) {
      out = whole;
    } else {
      for (final (re, _, tpl) in _t) {
        final mm = re.firstMatch(ko);
        if (mm == null) continue;
        out = tpl.replaceAllMapped(_slot, (x) => tr(mm.group(int.parse(x[1]!) + 1) ?? ''));
        break;
      }
    }
    // 「💡 mắc = 비싸다」「☕ 수업 끝나고」처럼 앞에 그림 글자·기호가 붙은 내용 — 앞을 떼고 뒤만 옮긴다(헝가리어 앱 방식, 12-08)
    if (identical(out, ko)) {
      final pm = _lead.firstMatch(trimmed);
      if (pm != null) {
        final rest = tr(pm[2]!);
        if (rest != pm[2]) out = ko.replaceFirst(trimmed, '${pm[1]}$rest');
      }
    }
    // 영어 화면: 「1 episodes」 → 「1 episode」(번역 원고는 복수 한 가지라 1 일 때만 고친다 — EN_SCREEN_CHECK 12-10)
    if (code == 'en' && !identical(out, ko)) out = out.replaceAllMapped(_enOne, (m) => '${m[1]}1 ${m[2]}');
    if (_memo.length > 4000) _memo.clear();
    return _memo[ko] = out;
  }

  static final _enOne = RegExp(r'(^|[^\d.,/])\b1 (episode|session|day|item|sentence|word|question|line|card|lesson|pattern|example|level|point|time|minute|second)s\b');
}

/// 「A → B」 사이 화살표 — 오른쪽에서 왼쪽으로 쓰는 화면(아랍어·페르시아어)에서는 차례가 거꾸로 그려지므로 ←(12-13).
String get arrowFwd => UiLang.rtl ? '←' : '→';

extension UiLangString on String {
  /// 화면 언어로 옮긴 문장.
  String get tr => UiLang.tr(this);
}
