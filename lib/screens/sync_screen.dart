import 'package:flutter/material.dart' hide Text;
import '../core/tr_text.dart';

import '../core/app_prefs.dart';
import '../core/theme.dart';
import '../services/content_sync.dart';

/// 그림·회화 음성 내려받기 화면 — **묻기 전에는 받지 않는다**(12-25 사용자 승인, 독일어앱과 같게).
/// 개수·크기와 와이파이 권장 글을 보이고 「지금 받기 / 나중에」. 「나중에」·「멈추기」는 정말 멈추고, 설정에서 이어 받는다.
/// 받는 중에 앱을 먼저 열면 뒤에서 계속 받는다(받기를 누른 뒤에만). 못 받은 것이 있으면 개수를 알리고 다시 받게 한다.
/// [next] 가 있으면 켤 때(끝나면 다음 화면으로), 없으면 설정에서 연 것(끝나도 그대로 있고 뒤로 간다).
class SyncScreen extends StatefulWidget {
  final Widget? next;
  const SyncScreen({super.key, this.next});

  /// 한 번 넘어가면 화면 언어를 바꿔 앱이 다시 그려져도 다시 띄우지 않는다.
  static bool done = false;

  @override
  State<SyncScreen> createState() => _SyncScreenState();
}

class _SyncScreenState extends State<SyncScreen> {
  final _sync = ContentSync.instance;
  bool _left = false;
  bool _failed = false; // 끝까지 받으려 했으나 남은 것이 있다(멈춘 것은 아님)
  int _run = 0; // 받기·멈추기를 누를 때마다 오름 — 앞서 누른 받기가 늦게 끝나도 화면을 바꾸지 않게
  bool _checking = false;
  bool get _inSettings => widget.next == null;

  @override
  void initState() {
    super.initState();
    if (_inSettings) _check();
  }

  Future<void> _check() async {
    if (_sync.progress.value.running) return;
    setState(() => _checking = true);
    await _sync.recheck(region: AppPrefs.regionKey, female: AppPrefs.isFemale);
    if (mounted) setState(() => _checking = false);
  }

  Future<void> _start() async {
    final run = ++_run;
    setState(() => _failed = false);
    await _sync.download();
    if (!mounted || _left || run != _run) return;
    final done = _sync.progress.value.phase == 'done';
    if (!_inSettings && done) return _go();
    setState(() => _failed = !done);
  }

  Future<void> _later() async {
    _run++;
    setState(() => _failed = false);
    await _sync.later();
    if (mounted && !_inSettings) _go();
  }

  void _go() {
    if (_left) return;
    _left = true;
    if (_inSettings) {
      Navigator.of(context).pop();
      return;
    }
    SyncScreen.done = true;
    Navigator.of(context).pushReplacement(PageRouteBuilder(
      pageBuilder: (_, _, _) => widget.next!,
      transitionsBuilder: (_, a, _, child) => FadeTransition(opacity: a, child: child),
      transitionDuration: const Duration(milliseconds: 350),
    ));
  }

  Widget _title(String s) => Text(s, textAlign: TextAlign.center, style: const TextStyle(fontSize: 18, fontWeight: FontWeight.w800, color: AppTheme.ink));
  Widget _note(String s) => Padding(
      padding: const EdgeInsets.only(top: 8), child: Text(s, textAlign: TextAlign.center, style: const TextStyle(fontSize: 13, color: AppTheme.ink2, height: 1.5)));
  Widget _main(String s, VoidCallback f) => Padding(
      padding: const EdgeInsets.only(top: 22),
      child: FilledButton(
          onPressed: f,
          style: FilledButton.styleFrom(backgroundColor: AppTheme.ink, foregroundColor: Colors.white, minimumSize: const Size.fromHeight(50), shape: const StadiumBorder()),
          child: Text(s, textAlign: TextAlign.center, style: const TextStyle(fontWeight: FontWeight.w800))));
  Widget _sub(String s, VoidCallback f) => Padding(
      padding: const EdgeInsets.only(top: 10),
      child: OutlinedButton(
          onPressed: f,
          style: OutlinedButton.styleFrom(foregroundColor: AppTheme.ink, side: const BorderSide(color: AppTheme.line), minimumSize: const Size.fromHeight(46), shape: const StadiumBorder()),
          child: Text(s, textAlign: TextAlign.center, style: const TextStyle(fontWeight: FontWeight.w700))));

  List<Widget> _body(SyncProgress p) {
    if (_checking) return const [Center(child: CircularProgressIndicator())];
    final (n, mb) = _sync.estimate; // 아직 안 받은 것만
    if (p.running) {
      return [
        _title('그림과 음성을 내려받는 중'),
        const SizedBox(height: 22),
        ClipRRect(
          borderRadius: BorderRadius.circular(8),
          child: LinearProgressIndicator(value: p.total == 0 ? null : p.ratio, minHeight: 10, backgroundColor: AppTheme.card, color: AppTheme.langVi),
        ),
        const SizedBox(height: 10),
        Text('${p.done} / ${p.total}', textAlign: TextAlign.center, style: const TextStyle(fontSize: 12, color: AppTheme.muted)),
        const SizedBox(height: 12),
        if (!_inSettings) _sub('앱 먼저 열기(뒤에서 계속 받아요)', _go),
        _sub(_inSettings ? '멈추기' : '멈추고 앱 열기', _later),
      ];
    }
    if (!_sync.known) {
      return [
        _title('내려받을 목록을 불러오지 못했어요'),
        _note('인터넷 연결을 확인하고 다시 눌러 주세요.'),
        _main('다시 시도', _check),
      ];
    }
    if (n == 0) return [_title('그림과 음성을 모두 받았어요')];
    return [
      _title(_failed ? '아직 못 받은 것이 있어요' : '그림과 음성 내려받기'),
      const SizedBox(height: 14),
      Text('파일 $n개 · 약 ${mb}MB', textAlign: TextAlign.center, style: const TextStyle(fontSize: 15, fontWeight: FontWeight.w800, color: AppTheme.ink)),
      _note(_failed ? '인터넷 연결을 확인하고 다시 눌러 주세요.' : '받아 두면 그림과 회화 음성이 기다리지 않고 바로 나와요. 와이파이에서 받기를 권해요.'),
      if (!_inSettings) _note('「나중에」를 고르면 받지 않고 앱을 열어요. 설정에서 언제든 받을 수 있어요.'),
      _main(_failed ? '다시 받기' : '지금 받기', _start),
      if (!_inSettings) _sub('나중에', _later),
    ];
  }

  @override
  Widget build(BuildContext context) => Scaffold(
        backgroundColor: AppTheme.washed,
        appBar: _inSettings ? AppBar(backgroundColor: AppTheme.washed, elevation: 0) : null,
        body: SafeArea(
          child: Center(
            child: SingleChildScrollView(
              padding: const EdgeInsets.all(28),
              child: ConstrainedBox(
                constraints: const BoxConstraints(maxWidth: 420),
                child: ValueListenableBuilder<SyncProgress>(
                  valueListenable: _sync.progress,
                  builder: (context, p, _) => Column(mainAxisSize: MainAxisSize.min, crossAxisAlignment: CrossAxisAlignment.stretch, children: [
                    if (!_inSettings) ...const [
                      Text('베트남어 유니버스',
                          textAlign: TextAlign.center, style: TextStyle(fontSize: 26, fontWeight: FontWeight.w900, color: AppTheme.ink, letterSpacing: -0.6)),
                      SizedBox(height: 28),
                    ],
                    ..._body(p),
                  ]),
                ),
              ),
            ),
          ),
        ),
      );
}
