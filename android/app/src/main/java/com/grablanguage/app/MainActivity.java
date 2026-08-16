package com.grablanguage.app;

import android.app.Activity;
import android.content.res.AssetManager;
import android.os.Bundle;
import android.view.ViewGroup;
import android.view.WindowManager;
import android.webkit.WebSettings;
import android.webkit.WebView;

import java.io.File;
import java.io.FileOutputStream;
import java.io.IOException;
import java.io.InputStream;
import java.io.OutputStream;

/**
 * Grab — 단일 WebView 셸.
 * 에셋(web/)을 내부 저장소로 복사한 뒤, 앱 내부 로컬 HTTP 서버(WebServer)로 서빙하고
 * http://127.0.0.1:PORT/index.html 를 로드한다.
 * → 진짜 HTTP + Range 라서 <video> 의 seek/탐색이 정상(브라우저와 동일).
 */
public class MainActivity extends Activity {

    private WebView web;
    private WebServer server;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);

        File webDir = new File(getFilesDir(), "web");
        try { copyAsset("web", webDir); } catch (IOException e) { e.printStackTrace(); }

        int port = 0;
        try {
            server = new WebServer(0, webDir);         // 0 = 빈 포트 자동 선택
            server.start();
            port = server.getListeningPort();
        } catch (IOException e) {
            e.printStackTrace();
        }

        web = new WebView(this);
        web.setLayoutParams(new ViewGroup.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.MATCH_PARENT));

        WebSettings ws = web.getSettings();
        ws.setJavaScriptEnabled(true);
        ws.setDomStorageEnabled(true);
        ws.setMediaPlaybackRequiresUserGesture(false);

        setContentView(web);
        web.loadUrl("http://127.0.0.1:" + port + "/index.html");
    }

    /** assets/<path> 를 outDir 로 재귀 복사(덮어쓰기). */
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

    @Override
    protected void onDestroy() {
        if (server != null) server.stop();
        super.onDestroy();
    }
}
