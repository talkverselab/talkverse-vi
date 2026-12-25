import 'dart:async';
import 'dart:convert';
import 'dart:io';

import 'package:crypto/crypto.dart';
import 'package:flutter/widgets.dart';
import 'package:path_provider/path_provider.dart';
import 'package:shared_preferences/shared_preferences.dart';
import '../core/embed_env.dart';

/// 그림(장면 컷·단어 그림) 기기 내려받기 + 버전 관리 — 사용자 지시 2026-11-04(일본어앱 `content_sync.dart` 를 베트남어로 옮김)
/// "앱 시작할 때 로딩하면서 다운로드 받고, 업데이트 번호가 다르면 갱신".
///
/// - 시작 때 매니페스트 둘(단어 그림 `/art/vi/manifest`, 장면 컷 `/art/vi/scene/manifest`)을 받아
///   기기에 맞는 크기(폰 584·512, 태블릿 1168·512)의 파일 목록을 만들고, 그 목록의 `?v=` 해시로 **그림 버전**을 계산한다.
/// - 저장된 버전과 다르면(처음 설치 포함) `SyncScreen` 이 **개수·크기를 보여 주고 묻는다** — 누르기 전에는 받지 않는다(12-25 사용자 승인).
///   「나중에」 = 받지 않고 앱을 열며, 다음에 켤 때도 다시 묻지 않는다(설정의 「그림과 음성 내려받기」에서 이어 받기).
///   받은 파일은 남고 바뀐 파일만 받는다(같은 `?v=` 는 건너뜀). 아직 없는 그림은 네트워크로 바로 보인다.
/// - 파일은 앱 지원 폴더 `art/<키>` 에 두고, 색인 `art/index.json`(키 → v) 으로 관리한다.
/// - 그림을 그리는 쪽은 `artProvider(url)` 로 — 기기에 있으면 파일, 없으면 네트워크.
/// - 베트남어앱은 회화·단어를 번들 JSON 에서 바로 읽어 DB 버전 번호가 필요 없다.
/// - 회화 음성(mp4, 2026-11-07): 남부 `/art/vi/audio/manifest`, 북부 `/art/vin/audio/manifest`. 재생은 `DialogueAudio`.
///   둘 다 색인에 넣고, 내려받기는 지금 방언·학습자 성별 판만 한다(다른 판은 주소로 바로 재생).

/// 회화 음성 한 줄. key 는 `?v=` 포함, text = 그 음성이 읽는 본문, rd = 한글 독음, ko = 한국어 뜻.
class AudioLine {
  final String key;
  final int ms;
  final String text, rd, ko;
  const AudioLine(this.key, this.ms, this.text, this.rd, this.ko);
}

class SyncProgress {
  final String phase; // idle | manifest | download | done | offline
  final int done, total;
  final bool running;
  const SyncProgress(this.phase, this.done, this.total, this.running);
  double get ratio => total == 0 ? 0 : done / total;
}

class ContentSync {
  ContentSync._({Directory? dir, Future<String?> Function(String url)? fetch, Future<bool> Function(String key)? fetchFile})
      : _testDir = dir, _testFetch = fetch, _testFile = fetchFile;
  static ContentSync instance = ContentSync._();

  /// 시험용 — 폴더와 받는 일을 바꿔 끼운다.
  @visibleForTesting
  ContentSync.forTest({required Directory dir, required Future<String?> Function(String url) fetch, required Future<bool> Function(String key) fetchFile})
      : this._(dir: dir, fetch: fetch, fetchFile: fetchFile);
  final Directory? _testDir;
  final Future<String?> Function(String url)? _testFetch;
  final Future<bool> Function(String key)? _testFile;

  static const wordsManifestUrl = 'https://auth.talkverse.uk/art/vi/manifest';
  static const sceneManifestUrl = 'https://auth.talkverse.uk/art/vi/scene/manifest';
  /// 회화 음성: 방언 → 주소. 아직 없거나 실패해도 그림 동기화는 그대로 간다.
  static const audioManifestUrls = {
    'south': 'https://auth.talkverse.uk/art/vi/audio/manifest',
    'north': 'https://auth.talkverse.uk/art/vin/audio/manifest',
  };
  static final _prefAudio = pk('art_audio_manifest_v1_'); // + 방언
  static final _prefVersion = pk('art_version_v1');
  static final _prefLater = pk('art_later_v1'); // 「나중에」를 눌렀다 — 켤 때 묻지 않는다
  static final _prefScene = pk('art_scene_manifest_v1');
  static const _concurrency = 6;

  final ValueNotifier<SyncProgress> progress = ValueNotifier(const SyncProgress('idle', 0, 0, false));
  Directory? _dir;
  final Map<String, String> _index = {}; // 키(?v 뺀 것) → v
  final Map<String, String> _wanted = {}; // 키 → v (이번 버전 목록)
  final Set<String> _all = {}; // 판 번호용 — 방언·성별과 상관없이 목록 전체(골랐다고 판이 바뀌어 또 묻지 않게)
  String _base = 'https://auth.talkverse.uk/art';
  String? _wantedVersion;
  bool _large = false;
  bool _cancel = false;
  String _region = 'south';
  bool _female = false;
  Map<String, Map<String, Map<int, Map<String, AudioLine>>>> audioIndex = {}; // 방언 → 편id → {턴 → {m|f → 음성}}
  Map<String, Map<int, String>> sceneIndex = {}; // 편id → {컷 → 키(?v 포함)} — ArtService 가 네트워크 전에 본다
  String get base => _base;

  /// 시작 때 한 번(설정의 내려받기 화면에서도 다시). 색인을 읽고 매니페스트를 받아 "물어볼 게 있는지"를 돌려준다
  /// (오프라인이거나 전에 「나중에」를 골랐으면 false). 파일은 받지 않는다.
  Future<bool> init({bool large = false, String region = 'south', bool female = false}) async {
    if (_running != null) return false; // 받는 중에는 목록을 바꾸지 않는다
    _large = large;
    _region = region;
    _female = female;
    try {
      _dir = _testDir ?? Directory('${(await getApplicationSupportDirectory()).path}/${pk('art')}');
      if (!await _dir!.exists()) await _dir!.create(recursive: true);
      final f = File('${_dir!.path}/index.json');
      if (await f.exists()) _index.addAll((json.decode(await f.readAsString()) as Map).cast<String, String>());
    } catch (e) {
      debugPrint('ContentSync: 색인 읽기 실패 $e');
    }
    final prefs = await SharedPreferences.getInstance();
    // 저장된 장면 매니페스트가 있으면 먼저 색인으로(오프라인 대비)
    final cachedScene = prefs.getString(_prefScene);
    if (cachedScene != null) _applyScene(cachedScene);
    for (final r in audioManifestUrls.keys) {
      final c = prefs.getString('$_prefAudio$r');
      if (c != null) _applyAudio(r, c);
    }
    progress.value = const SyncProgress('manifest', 0, 0, true);
    final ok = await _fetchManifests(prefs);
    if (!ok) {
      progress.value = const SyncProgress('offline', 0, 0, false);
      return false;
    }
    final missing = _missing.length;
    final stored = prefs.getString(_prefVersion);
    final need = missing > 0 && stored != _wantedVersion;
    progress.value = SyncProgress(missing > 0 ? 'download' : 'done', _wanted.length - missing, _wanted.length, false);
    if (missing == 0 && stored != _wantedVersion) await prefs.setString(_prefVersion, _wantedVersion!);
    return need && !(prefs.getBool(_prefLater) ?? false);
  }

  /// 설정에서 다시 확인 — 그사이 방언·성별이 바뀌었으면 받을 목록도 그에 맞춘다.
  Future<void> recheck({required String region, required bool female}) => init(large: _large, region: region, female: female);

  /// 받을 목록을 알고 있는지(한 번도 못 받았으면 false).
  bool get known => _wantedVersion != null;

  /// 「나중에」·「멈추기」 — 받기를 정말 멈추고, 다음에 켤 때도 묻지 않는다.
  Future<void> later() async {
    cancel();
    final prefs = await SharedPreferences.getInstance();
    if (!_want) await prefs.setBool(_prefLater, true); // 그사이 다시 받기를 눌렀으면 두지 않는다
  }

  Iterable<MapEntry<String, String>> get _missing => _wanted.entries.where((e) => _index[e.key] != e.value);

  Future<bool> _fetchManifests(SharedPreferences prefs) async {
    try {
      // 넷을 함께 받는다(차례로 받으면 그만큼 시작이 늦다)
      final audio = {
        for (final e in audioManifestUrls.entries)
          e.key: _get(e.value).then<String?>((v) => v, onError: (Object err) {
            debugPrint('ContentSync: 음성 매니페스트 없음 ${e.key} $err');
            return null;
          }),
      };
      final (w, s) = await (_get(wordsManifestUrl), _get(sceneManifestUrl)).wait;
      if (w == null || s == null) return false;
      _wanted.clear();
      _all.clear();
      final wj = json.decode(w) as Map<String, dynamic>;
      _base = (wj['base'] as String? ?? _base).replaceAll(RegExp(r'/$'), '');
      for (final it in (wj['items'] as List? ?? const [])) {
        final k = (it as Map)['key_512'] as String?;
        if (k != null) _put(k);
      }
      _applyScene(s);
      await prefs.setString(_prefScene, s);
      for (final e in audioManifestUrls.entries) {
        final a = await audio[e.key];
        if (a != null && _applyAudio(e.key, a)) {
          await prefs.setString('$_prefAudio${e.key}', a);
        } else {
          final old = prefs.getString('$_prefAudio${e.key}');
          if (old != null) _applyAudio(e.key, old); // _wanted 를 비웠으니 저장본으로 다시 채운다
        }
      }
      final keys = _all.toList()..sort();
      _wantedVersion = sha1.convert(utf8.encode(keys.join('\n'))).toString().substring(0, 16);
      return true;
    } catch (e) {
      debugPrint('ContentSync: 매니페스트 실패 $e');
      return false;
    }
  }

  /// 음성 매니페스트 → 색인 + 받을 목록(지금 방언·학습자 성별 판만).
  bool _applyAudio(String region, String body) {
    try {
      final aj = json.decode(body) as Map<String, dynamic>;
      final mine = _female ? 'f' : 'm';
      final idx = <String, Map<int, Map<String, AudioLine>>>{};
      for (final it in (aj['items'] as List? ?? const [])) {
        final m = it as Map<String, dynamic>;
        final ep = m['episode'] as String?, k = m['key'] as String?, voice = m['voice'] as String?;
        final turn = m['turn'];
        if (ep == null || k == null || voice == null || turn is! int) continue;
        String s(String f) => m[f] is String ? m[f] as String : '';
        idx.putIfAbsent(ep, () => {}).putIfAbsent(turn, () => {})[voice] = AudioLine(k, (m['ms'] as num?)?.toInt() ?? 0, s('text'), s('rd'), s('ko'));
        _all.add(k);
        if (region == _region && voice == mine) _put(k);
      }
      audioIndex[region] = idx;
      return true;
    } catch (e) {
      debugPrint('ContentSync: 음성 매니페스트 해석 실패 $e');
      return false;
    }
  }

  void _applyScene(String body) {
    try {
      final sj = json.decode(body) as Map<String, dynamic>;
      _base = (sj['base'] as String? ?? _base).replaceAll(RegExp(r'/$'), '');
      final idx = <String, Map<int, String>>{};
      for (final it in (sj['items'] as List? ?? const [])) {
        final m = it as Map<String, dynamic>;
        final k = (_large ? m['key_1168'] : m['key_584']) as String? ?? m['key_1168'] as String?;
        final ep = m['episode'] as String?;
        final cut = m['cut'];
        if (k == null || ep == null || cut is! int) continue;
        idx.putIfAbsent(ep, () => {})[cut] = k;
        _put(k);
      }
      sceneIndex = idx;
    } catch (e) {
      debugPrint('ContentSync: 장면 매니페스트 해석 실패 $e');
    }
  }

  void _put(String keyWithV) {
    _all.add(keyWithV);
    final i = keyWithV.indexOf('?v=');
    final key = i < 0 ? keyWithV : keyWithV.substring(0, i);
    final v = i < 0 ? '0' : keyWithV.substring(i + 3);
    _wanted[key] = v;
  }

  /// 모자란 파일을 내려받는다(여러 번 불러도 한 번만 돈다). 끝나면 버전을 저장. 사용자가 「받기」를 눌렀을 때만 부른다.
  Future<void>? _running;
  bool _want = false; // 마지막에 누른 것 — 받기 true, 멈춤 false
  Future<void> download() async {
    _want = true;
    if (_running != null && _cancel) {
      await _running; // 멈추는 중이면 다 멈춘 뒤 새로
      if (!_want) return; // 기다리는 사이 또 멈췄다
    }
    await (_running ??= _download().whenComplete(() => _running = null));
  }

  Future<void> _download() async {
    _cancel = false;
    final prefs = await SharedPreferences.getInstance();
    if (!_cancel) await prefs.remove(_prefLater);
    final q = _missing.toList();
    var done = _wanted.length - q.length;
    progress.value = SyncProgress('download', done, _wanted.length, true);
    var since = 0, failsInRow = 0;
    Future<void> worker() async {
      while (q.isNotEmpty && !_cancel && failsInRow < _giveUp) {
        final e = q.removeAt(0);
        if (await _fetchFile(e.key, e.value)) {
          _index[e.key] = e.value;
          since++;
          done++;
          failsInRow = 0;
        } else {
          failsInRow++;
        }
        if (_cancel) break;
        progress.value = SyncProgress('download', done, _wanted.length, true);
        if (since >= 20) {
          since = 0;
          await _saveIndex();
        }
      }
    }
    await Future.wait([for (var i = 0; i < _concurrency; i++) worker()]);
    await _saveIndex();
    final left = _missing.length;
    if (left == 0 && _wantedVersion != null) await prefs.setString(_prefVersion, _wantedVersion!);
    progress.value = SyncProgress(left == 0 ? 'done' : 'download', _wanted.length - left, _wanted.length, _cancel && _want); // 멈춘 뒤 바로 다시 눌렀으면 곧 새로 받는다
  }

  /// 잇달아 이만큼 실패하면 인터넷이 끊긴 것으로 보고 그만둔다(수천 개를 하나씩 기다리지 않게).
  static const _giveUp = 24;

  final Set<HttpClient> _clients = {};
  void cancel() {
    _cancel = true;
    _want = false;
    for (final c in _clients.toList()) {
      c.close(force: true); // 받던 파일도 끊는다
    }
  }

  Future<bool> _fetchFile(String key, String v) async {
    if (_testFile != null) return _testFile(key);
    try {
      final f = File('${_dir!.path}/$key');
      await f.parent.create(recursive: true);
      if (_cancel) return false;
      final client = HttpClient()..connectionTimeout = const Duration(seconds: 10);
      _clients.add(client);
      try {
        final req = await client.getUrl(Uri.parse('$_base/$key${v == '0' ? '' : '?v=$v'}'));
        req.headers.set(HttpHeaders.userAgentHeader, 'talkverse-vi/0.1');
        final res = await req.close().timeout(const Duration(seconds: 40));
        if (res.statusCode != 200) return false;
        final tmp = File('${f.path}.part');
        final sink = tmp.openWrite();
        await res.pipe(sink);
        await tmp.rename(f.path);
        return true;
      } finally {
        _clients.remove(client);
        client.close(force: true);
      }
    } catch (e) {
      debugPrint('ContentSync: 받기 실패 $key $e');
      return false;
    }
  }

  Future<void> _saveIndex() async {
    try {
      await File('${_dir!.path}/index.json').writeAsString(json.encode(_index), flush: true);
    } catch (_) {}
  }

  /// 그림 주소(또는 키) → 기기 파일이 있으면 FileImage, 없으면 NetworkImage.
  ImageProvider provider(String url) {
    final f = localFile(url);
    return f != null ? FileImage(f) : NetworkImage(url);
  }

  File? localFile(String url) {
    if (_dir == null) return null;
    var key = url;
    if (key.startsWith(_base)) key = key.substring(_base.length);
    final i = key.indexOf('?v=');
    final v = i < 0 ? '0' : key.substring(i + 3);
    if (i >= 0) key = key.substring(0, i);
    key = key.replaceFirst(RegExp(r'^/'), '');
    if (_index[key] != v) return null;
    final f = File('${_dir!.path}/$key');
    return f.existsSync() ? f : null;
  }

  Future<String?> _get(String url) async {
    if (_testFetch != null) return _testFetch(url);
    final client = HttpClient()..connectionTimeout = const Duration(seconds: 8);
    try {
      final req = await client.getUrl(Uri.parse(url));
      req.headers.set(HttpHeaders.userAgentHeader, 'talkverse-vi/0.1');
      final res = await req.close().timeout(const Duration(seconds: 12));
      if (res.statusCode != 200) return null;
      return await res.transform(utf8.decoder).join().timeout(const Duration(seconds: 30));
    } finally {
      client.close(force: true);
    }
  }

  /// 아직 안 받은 파일 수·대략 크기(MB) — 묻는 화면 안내용. 한 개 크기는 서버 파일 60개씩 잰 평균(12-25, KB).
  (int, int) get estimate {
    final keys = _missing.map((e) => e.key).toList();
    final cuts = keys.where((k) => k.startsWith('scene/')).length;
    final aud = keys.where((k) => k.startsWith('audio/')).length;
    final kb = cuts * (_large ? 88 : 31) + aud * 27 + (keys.length - cuts - aud) * 20;
    return (keys.length, (kb / 1024).ceil());
  }
}

/// 그림 주소 → 기기 파일 우선 ImageProvider(모든 Image.network 자리에서 쓴다).
ImageProvider artProvider(String url) => ContentSync.instance.provider(url);
