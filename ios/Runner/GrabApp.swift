import SwiftUI
import WebKit

/// 번들의 웹 앱(app/index.html)을 앱 안 로컬 HTTP 서버로 띄운다 — 안드로이드 MainActivity 와 같은 구조.
@main
struct GrabApp: App {
    var body: some Scene {
        WindowGroup {
            WebView()
                .background(Color.white)
        }
    }
}

struct WebView: UIViewRepresentable {
    private static let server: LocalServer? = {
        guard let root = Bundle.main.url(forResource: "app", withExtension: nil) else { return nil }
        return try? LocalServer(root: root)
    }()

    func makeUIView(context: Context) -> WKWebView {
        let cfg = WKWebViewConfiguration()
        cfg.allowsInlineMediaPlayback = true
        cfg.mediaTypesRequiringUserActionForPlayback = []
        let web = WKWebView(frame: .zero, configuration: cfg)
        web.isOpaque = false
        web.backgroundColor = .white
        web.scrollView.bounces = false
        web.scrollView.contentInsetAdjustmentBehavior = .never
        if let server = Self.server {
            server.whenReady { port in
                DispatchQueue.main.async {
                    web.load(URLRequest(url: URL(string: "http://127.0.0.1:\(port)/index.html")!))
                }
            }
        }
        return web
    }

    func updateUIView(_ web: WKWebView, context: Context) {}
}
