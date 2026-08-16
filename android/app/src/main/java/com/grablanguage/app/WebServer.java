package com.grablanguage.app;

import java.io.File;
import java.io.FileInputStream;
import java.io.IOException;

import fi.iki.elonen.NanoHTTPD;

/**
 * 앱 내부 로컬 HTTP 서버 (127.0.0.1).
 * filesDir/web 를 서빙하며 HTTP Range(206) 를 제대로 처리한다.
 * → <video> 의 seek/탐색이 정상 동작(브라우저의 python http.server 와 동일).
 */
public class WebServer extends NanoHTTPD {

    private final File root;

    public WebServer(int port, File root) {
        super("127.0.0.1", port);
        this.root = root;
    }

    @Override
    public Response serve(IHTTPSession session) {
        String uri = session.getUri();
        if (uri == null || uri.equals("/")) uri = "/index.html";

        File f = new File(root, uri);
        try {
            if (!f.getCanonicalPath().startsWith(root.getCanonicalPath())
                    || !f.exists() || f.isDirectory()) {
                return newFixedLengthResponse(Response.Status.NOT_FOUND, "text/plain", "404");
            }
        } catch (IOException e) {
            return newFixedLengthResponse(Response.Status.INTERNAL_ERROR, "text/plain", "err");
        }

        String mime = mimeFor(f.getName());
        long len = f.length();
        String range = session.getHeaders().get("range");

        try {
            if (range != null && range.startsWith("bytes=")) {
                long start = 0, end = len - 1;
                String[] p = range.substring(6).split("-");
                if (p.length > 0 && !p[0].trim().isEmpty()) start = Long.parseLong(p[0].trim());
                if (p.length > 1 && !p[1].trim().isEmpty()) end = Long.parseLong(p[1].trim());
                if (end > len - 1) end = len - 1;
                if (start > end) start = 0;
                long clen = end - start + 1;

                FileInputStream fis = new FileInputStream(f);
                long skipped = 0;
                while (skipped < start) { long s = fis.skip(start - skipped); if (s <= 0) break; skipped += s; }

                Response res = newFixedLengthResponse(Response.Status.PARTIAL_CONTENT, mime, fis, clen);
                res.addHeader("Accept-Ranges", "bytes");
                res.addHeader("Content-Range", "bytes " + start + "-" + end + "/" + len);
                return res;
            } else {
                Response res = newFixedLengthResponse(Response.Status.OK, mime, new FileInputStream(f), len);
                res.addHeader("Accept-Ranges", "bytes");
                return res;
            }
        } catch (IOException e) {
            return newFixedLengthResponse(Response.Status.INTERNAL_ERROR, "text/plain", e.getMessage());
        }
    }

    private static String mimeFor(String n) {
        n = n.toLowerCase();
        if (n.endsWith(".html")) return "text/html";
        if (n.endsWith(".js"))   return "application/javascript";
        if (n.endsWith(".json")) return "application/json";
        if (n.endsWith(".css"))  return "text/css";
        if (n.endsWith(".mp4"))  return "video/mp4";
        if (n.endsWith(".png"))  return "image/png";
        if (n.endsWith(".svg"))  return "image/svg+xml";
        return "application/octet-stream";
    }
}
