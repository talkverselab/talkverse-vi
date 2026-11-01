import Foundation
import Network

/// 127.0.0.1 전용 정적 파일 서버(GET/HEAD, Range 206) — 안드로이드 WebServer.java 와 같은 역할.
final class LocalServer {
    private let root: URL
    private let listener: NWListener
    private let queue = DispatchQueue(label: "grab.localserver")
    private var waiting: [(UInt16) -> Void] = []
    private var port: UInt16?

    init(root: URL) throws {
        self.root = root.standardizedFileURL
        let params = NWParameters.tcp
        params.requiredLocalEndpoint = .hostPort(host: "127.0.0.1", port: .any)
        listener = try NWListener(using: params)
        listener.stateUpdateHandler = { [weak self] state in
            guard let self, case .ready = state, let p = self.listener.port?.rawValue else { return }
            self.port = p
            let w = self.waiting; self.waiting = []
            w.forEach { $0(p) }
        }
        listener.newConnectionHandler = { [weak self] conn in self?.handle(conn) }
        listener.start(queue: queue)
    }

    func whenReady(_ f: @escaping (UInt16) -> Void) {
        queue.async { if let p = self.port { f(p) } else { self.waiting.append(f) } }
    }

    private func handle(_ conn: NWConnection) {
        conn.start(queue: queue)
        receive(conn, buffer: Data())
    }

    private func receive(_ conn: NWConnection, buffer: Data) {
        conn.receive(minimumIncompleteLength: 1, maximumLength: 65536) { [weak self] data, _, done, err in
            guard let self else { return }
            var buf = buffer
            if let data { buf.append(data) }
            if let end = buf.range(of: Data("\r\n\r\n".utf8)) {
                let head = String(decoding: buf[..<end.lowerBound], as: UTF8.self)
                self.respond(conn, head: head)
            } else if done || err != nil || buf.count > 65536 {
                conn.cancel()
            } else {
                self.receive(conn, buffer: buf)
            }
        }
    }

    private func respond(_ conn: NWConnection, head: String) {
        let lines = head.components(separatedBy: "\r\n")
        let parts = (lines.first ?? "").split(separator: " ")
        guard parts.count >= 2, parts[0] == "GET" || parts[0] == "HEAD" else { return send(conn, 405, "text/plain", Data()) }
        var path = String(parts[1]).components(separatedBy: "?")[0]
        path = path.removingPercentEncoding ?? path
        if path.hasSuffix("/") { path += "index.html" }
        let file = root.appendingPathComponent(String(path.drop(while: { $0 == "/" }))).standardizedFileURL
        guard file.path.hasPrefix(root.path), file.lastPathComponent != "Info.plist", let body = try? Data(contentsOf: file) else {
            return send(conn, 404, "text/plain", Data("not found".utf8))
        }
        // 번들 최상위를 서빙하므로 웹 파일 형식만 내준다(실행 파일·Info.plist 등은 404)
        guard let type = Self.mime[file.pathExtension.lowercased()] else {
            return send(conn, 404, "text/plain", Data("not found".utf8))
        }
        let isHead = parts[0] == "HEAD"
        if let range = lines.first(where: { $0.lowercased().hasPrefix("range:") }),
           let r = Self.parseRange(range, size: body.count) {
            let slice = body.subdata(in: r)
            return send(conn, 206, type, isHead ? Data() : slice, length: slice.count,
                        extra: "Content-Range: bytes \(r.lowerBound)-\(r.upperBound - 1)/\(body.count)\r\n")
        }
        send(conn, 200, type, isHead ? Data() : body, length: body.count)
    }

    private static func parseRange(_ line: String, size: Int) -> Range<Int>? {
        guard let spec = line.split(separator: "=", maxSplits: 1).last, size > 0 else { return nil }
        let ab = spec.split(separator: "-", omittingEmptySubsequences: false).map { $0.trimmingCharacters(in: .whitespaces) }
        guard ab.count == 2 else { return nil }
        var start = Int(ab[0]), end = Int(ab[1])
        if start == nil, let n = end { start = max(0, size - n); end = size - 1 }
        guard let s = start, s < size else { return nil }
        return s..<(min(end ?? size - 1, size - 1) + 1)
    }

    private func send(_ conn: NWConnection, _ code: Int, _ type: String, _ body: Data, length: Int? = nil, extra: String = "") {
        let reason = [200: "OK", 206: "Partial Content", 404: "Not Found", 405: "Method Not Allowed"][code] ?? "OK"
        var head = "HTTP/1.1 \(code) \(reason)\r\nContent-Type: \(type)\r\nContent-Length: \(length ?? body.count)\r\n"
        head += "Accept-Ranges: bytes\r\nCache-Control: no-store\r\nConnection: close\r\n\(extra)\r\n"
        var out = Data(head.utf8); out.append(body)
        conn.send(content: out, completion: .contentProcessed { _ in conn.cancel() })
    }

    private static let mime: [String: String] = [
        "html": "text/html; charset=utf-8", "js": "text/javascript; charset=utf-8", "css": "text/css; charset=utf-8",
        "json": "application/json; charset=utf-8", "png": "image/png", "jpg": "image/jpeg", "svg": "image/svg+xml",
        "mp4": "video/mp4", "m4a": "audio/mp4", "mp3": "audio/mpeg", "webm": "video/webm",
    ]
}
