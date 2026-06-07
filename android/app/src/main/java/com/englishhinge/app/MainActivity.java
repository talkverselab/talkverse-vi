package com.englishhinge.app;

import android.app.Activity;
import android.content.res.AssetManager;
import android.os.Bundle;
import android.view.ViewGroup;
import android.view.WindowManager;
import android.webkit.WebResourceRequest;
import android.webkit.WebResourceResponse;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;

import androidx.webkit.WebViewAssetLoader;

import java.io.File;
import java.io.FileOutputStream;
import java.io.IOException;
import java.io.InputStream;
import java.io.OutputStream;
import java.io.RandomAccessFile;
import java.util.HashMap;
import java.util.Map;

/**
 * English Hinge — 단일 WebView 셸.
 * 에셋(web/)을 내부 저장소로 복사 후 https://appassets.androidplatform.net/web/ 로 서빙.
 * 핵심: mp4 요청은 HTTP Range(206)로 직접 서빙 → <video> 의 seek/탐색 정상(hinge 이동 가능).
 *       (이 https+range 경로는 나중에 Supabase URL 로 그대로 대체됨)
 */
public class MainActivity extends Activity {

    private WebView web;
    private WebViewAssetLoader assetLoader;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);

        File webDir = new File(getFilesDir(), "web");
        try { copyAsset("web", webDir); } catch (IOException e) { e.printStackTrace(); }

        assetLoader = new WebViewAssetLoader.Builder()
                .addPathHandler("/web/", new WebViewAssetLoader.InternalStoragePathHandler(this, webDir))
                .build();

        web = new WebView(this);
        web.setLayoutParams(new ViewGroup.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.MATCH_PARENT));

        WebSettings ws = web.getSettings();
        ws.setJavaScriptEnabled(true);
        ws.setDomStorageEnabled(true);
        ws.setMediaPlaybackRequiresUserGesture(false);

        web.setWebViewClient(new WebViewClient() {
            @Override
            public WebResourceResponse shouldInterceptRequest(WebView v, WebResourceRequest req) {
                String path = req.getUrl().getPath();
                if (path != null && path.endsWith(".mp4")) {
                    File f = new File(getFilesDir(), path.startsWith("/") ? path.substring(1) : path);
                    if (f.exists()) {
                        WebResourceResponse r = rangeResponse(req, f);
                        if (r != null) return r;
                    }
                }
                return assetLoader.shouldInterceptRequest(req.getUrl());
            }
        });

        setContentView(web);
        web.loadUrl("https://appassets.androidplatform.net/web/index.html");
    }

    /** mp4 를 HTTP Range 지원으로 서빙(206 Partial Content) → <video> seek 정상. */
    private WebResourceResponse rangeResponse(WebResourceRequest req, File file) {
        try {
            final long total = file.length();
            long start = 0, end = total - 1;
            int status = 200;
            String range = req.getRequestHeaders().get("Range");
            if (range != null && range.startsWith("bytes=")) {
                String[] p = range.substring(6).split("-");
                if (!p[0].trim().isEmpty()) start = Long.parseLong(p[0].trim());
                if (p.length > 1 && !p[1].trim().isEmpty()) end = Long.parseLong(p[1].trim());
                if (end > total - 1) end = total - 1;
                status = 206;
            }
            final long length = end - start + 1;
            InputStream stream = new RangeStream(file, start, length);
            Map<String, String> h = new HashMap<>();
            h.put("Accept-Ranges", "bytes");
            h.put("Content-Length", Long.toString(length));
            if (status == 206) h.put("Content-Range", "bytes " + start + "-" + end + "/" + total);
            WebResourceResponse resp = new WebResourceResponse("video/mp4", null, stream);
            resp.setStatusCodeAndReasonPhrase(status, status == 206 ? "Partial Content" : "OK");
            resp.setResponseHeaders(h);
            return resp;
        } catch (Exception e) {
            return null;
        }
    }

    /** 파일의 [start, start+length) 구간만 읽는 InputStream. */
    private static class RangeStream extends InputStream {
        private final RandomAccessFile raf;
        private long remaining;
        RangeStream(File f, long start, long length) throws IOException {
            raf = new RandomAccessFile(f, "r");
            raf.seek(start);
            remaining = length;
        }
        @Override public int read() throws IOException {
            if (remaining <= 0) return -1;
            remaining--;
            return raf.read();
        }
        @Override public int read(byte[] b, int off, int len) throws IOException {
            if (remaining <= 0) return -1;
            int n = raf.read(b, off, (int) Math.min(len, remaining));
            if (n > 0) remaining -= n;
            return n;
        }
        @Override public void close() throws IOException { raf.close(); }
    }

    /** assets/<path> 를 outDir 로 재귀 복사. */
    private void copyAsset(String path, File out) throws IOException {
        AssetManager am = getAssets();
        String[] children = am.list(path);
        if (children != null && children.length > 0) {
            if (!out.exists()) out.mkdirs();
            for (String c : children) copyAsset(path + "/" + c, new File(out, c));
        } else {
            File parent = out.getParentFile();
            if (parent != null && !parent.exists()) parent.mkdirs();
            try (InputStream in = am.open(path); OutputStream os = new FileOutputStream(out)) {
                byte[] buf = new byte[8192];
                int n;
                while ((n = in.read(buf)) > 0) os.write(buf, 0, n);
            }
        }
    }

    @Override
    public void onBackPressed() {
        if (web != null && web.canGoBack()) web.goBack();
        else super.onBackPressed();
    }
}
