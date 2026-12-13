package com.samet.aciltip;

import android.Manifest;
import android.app.Activity;
import android.content.Intent;
import android.content.pm.PackageManager;
import android.graphics.Color;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.view.View;
import android.view.WindowInsets;
import android.view.WindowInsetsController;
import android.webkit.JavascriptInterface;
import android.webkit.WebChromeClient;
import android.webkit.WebResourceRequest;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;

import org.json.JSONObject;

public class MainActivity extends Activity {
    private WebView web;
    private android.widget.FrameLayout root;
    private Content content;
    private boolean pageReady = false;
    private Intent pendingIntent;
    private android.speech.tts.TextToSpeech tts; // Arrest koçu sesli uyarı (ilk kullanımda açılır)
    private boolean ttsReady = false;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        content = new Content(this);
        Content.ensureChannel(this);
        Content.schedule(this);

        web = new WebView(this);
        web.setBackgroundColor(Color.parseColor("#F6F2E9"));
        WebSettings s = web.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);
        s.setAllowFileAccess(true);
        s.setTextZoom(100);
        web.addJavascriptInterface(new Bridge(), "Android");
        web.setWebChromeClient(new WebChromeClient());
        web.setWebViewClient(new WebViewClient() {
            @Override
            public boolean shouldOverrideUrlLoading(WebView view, WebResourceRequest req) {
                Uri u = req.getUrl();
                if ("file".equals(u.getScheme())) return false;
                openExternal(u.toString());
                return true;
            }

            @Override
            public void onPageFinished(WebView view, String url) {
                pageReady = true;
                handleIntent(pendingIntent);
                pendingIntent = null;
            }
        });

        // Android 15 kenardan kenara çizim: WebView kendi dolgusunu yok saydığı için bir kapsayıcıya koyup
        // durum çubuğu ve gezinme çubuğu yüksekliği kadar boşluğu kapsayıcıya veriyoruz.
        root = new android.widget.FrameLayout(this);
        root.setBackgroundColor(Color.parseColor("#F6F2E9"));
        root.addView(web, new android.widget.FrameLayout.LayoutParams(-1, -1));
        root.setOnApplyWindowInsetsListener((v, insets) -> {
            int top, bottom;
            if (Build.VERSION.SDK_INT >= 30) {
                android.graphics.Insets i = insets.getInsets(WindowInsets.Type.systemBars() | WindowInsets.Type.ime());
                top = i.top; bottom = i.bottom;
            } else {
                top = insets.getSystemWindowInsetTop(); bottom = insets.getSystemWindowInsetBottom();
            }
            v.setPadding(0, top, 0, bottom);
            return insets;
        });

        setContentView(root);
        pendingIntent = getIntent();
        web.loadUrl("file:///android_asset/www/index.html");

        if (Build.VERSION.SDK_INT >= 33 && !content.prefs.getBoolean("askedNotif", false)
            && checkSelfPermission(Manifest.permission.POST_NOTIFICATIONS) != PackageManager.PERMISSION_GRANTED) {
            content.prefs.edit().putBoolean("askedNotif", true).apply();
            requestPermissions(new String[]{Manifest.permission.POST_NOTIFICATIONS}, 7);
        }
    }

    @Override
    protected void onNewIntent(Intent intent) {
        super.onNewIntent(intent);
        if (pageReady) handleIntent(intent); else pendingIntent = intent;
    }

    private void handleIntent(Intent i) {
        if (i == null) return;
        String topic = i.getStringExtra("topicId");
        String screen = i.getStringExtra("screen");
        if (topic != null) js("window.App && App.openFromNotification(" + JSONObject.quote(topic) + ")");
        else if ("updates".equals(screen)) js("window.App && App.tab('updates')");
        else if ("home".equals(screen)) js("window.App && App.tab('home')");
    }

    private void js(String code) {
        runOnUiThread(() -> web.evaluateJavascript(code, null));
    }

    private void openExternal(String url) {
        try { startActivity(new Intent(Intent.ACTION_VIEW, Uri.parse(url))); } catch (Exception ignored) { }
    }

    @Override
    public void onBackPressed() {
        web.evaluateJavascript("window.App ? App.back() : false", v -> {
            if (!"true".equals(v)) MainActivity.super.onBackPressed();
        });
    }

    @Override
    protected void onResume() {
        super.onResume();
        if (pageReady) js("window.App && App.onResume()");
    }

    /** JavaScript köprüsü: arayüz (assets/www) içerik, ayar ve eşitleme için bunu kullanır. */
    class Bridge {
        @JavascriptInterface public String read(String path) { return content.read(path); }
        @JavascriptInterface public String prefGet(String key, String def) { return content.prefs.getString("js_" + key, def); }
        @JavascriptInterface public void prefSet(String key, String value) { content.prefs.edit().putString("js_" + key, value).apply(); }
        @JavascriptInterface public String unread() { return new org.json.JSONArray(content.unread()).toString(); }
        @JavascriptInterface public void setUnread(String json) { content.prefs.edit().putString("unread", json).apply(); }
        @JavascriptInterface public void clearNotifications() { try { ((android.app.NotificationManager) getSystemService(NOTIFICATION_SERVICE)).cancelAll(); } catch (Exception ignored) { } }
        @JavascriptInterface public String baseUrl() { return content.baseUrl(); }
        @JavascriptInterface public String baseUrlOverride() { return content.prefs.getString("baseUrl", ""); }
        @JavascriptInterface public String defaultBaseUrl() { return Config.CONTENT_BASE_URL; }
        @JavascriptInterface public void setBaseUrl(String u) { content.prefs.edit().putString("baseUrl", u == null ? "" : u.trim()).apply(); }
        @JavascriptInterface public long lastSync() { return content.prefs.getLong("lastSync", 0); }
        @JavascriptInterface public String lastSyncError() { return content.prefs.getString("lastSyncError", ""); }
        @JavascriptInterface public boolean notifications() { return content.prefs.getBoolean("notif", true); }
        @JavascriptInterface public void setNotifications(boolean on) {
            content.prefs.edit().putBoolean("notif", on).apply();
            if (on && Build.VERSION.SDK_INT >= 33 && checkSelfPermission(Manifest.permission.POST_NOTIFICATIONS) != PackageManager.PERMISSION_GRANTED)
                runOnUiThread(() -> requestPermissions(new String[]{Manifest.permission.POST_NOTIFICATIONS}, 7));
        }
        @JavascriptInterface public String imageUrl(String src) { return content.imageUrl(src); }
        // Arrest koçu: ekran açık kalsın + titreşim
        @JavascriptInterface public void keepAwake(boolean on) {
            runOnUiThread(() -> { if (on) getWindow().addFlags(android.view.WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON); else getWindow().clearFlags(android.view.WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON); });
        }
        @JavascriptInterface public void vibrate(long ms) {
            try { android.os.Vibrator v = (android.os.Vibrator) getSystemService(VIBRATOR_SERVICE); if (v == null) return;
                if (Build.VERSION.SDK_INT >= 26) v.vibrate(android.os.VibrationEffect.createOneShot(ms, android.os.VibrationEffect.DEFAULT_AMPLITUDE)); else v.vibrate(ms); } catch (Exception ignored) { }
        }
        @JavascriptInterface public void speak(String text) {
            runOnUiThread(() -> {
                if (tts == null) {
                    tts = new android.speech.tts.TextToSpeech(MainActivity.this, st -> {
                        ttsReady = st == android.speech.tts.TextToSpeech.SUCCESS;
                        if (ttsReady) { tts.setLanguage(new java.util.Locale("tr", "TR")); tts.speak(text, android.speech.tts.TextToSpeech.QUEUE_FLUSH, null, "ar"); }
                    });
                } else if (ttsReady) tts.speak(text, android.speech.tts.TextToSpeech.QUEUE_FLUSH, null, "ar");
            });
        }
        @JavascriptInterface public void shareText(String text) {
            runOnUiThread(() -> {
                Intent i = new Intent(Intent.ACTION_SEND); i.setType("text/plain"); i.putExtra(Intent.EXTRA_TEXT, text);
                startActivity(Intent.createChooser(i, "Dökümü paylaş"));
            });
        }
        @JavascriptInterface public String version() { return Config.VERSION_NAME; }
        @JavascriptInterface public void openUrl(String url) { openExternal(url); }
        @JavascriptInterface public void setBars(String color, boolean darkTheme) {
            runOnUiThread(() -> {
                int c = Color.parseColor(color);
                getWindow().setStatusBarColor(c);
                getWindow().setNavigationBarColor(c);
                web.setBackgroundColor(c);
                root.setBackgroundColor(c);
                if (Build.VERSION.SDK_INT >= 30) {
                    WindowInsetsController wc = getWindow().getInsetsController();
                    if (wc != null) {
                        int mask = WindowInsetsController.APPEARANCE_LIGHT_STATUS_BARS | WindowInsetsController.APPEARANCE_LIGHT_NAVIGATION_BARS;
                        wc.setSystemBarsAppearance(darkTheme ? 0 : mask, mask);
                    }
                } else {
                    View d = getWindow().getDecorView();
                    d.setSystemUiVisibility(darkTheme ? 0 : View.SYSTEM_UI_FLAG_LIGHT_STATUS_BAR);
                }
            });
        }
        @JavascriptInterface public String appUpdate() { return content.appUpdate(); }
        @JavascriptInterface public int versionCode() { return Config.VERSION_CODE; }
        @JavascriptInterface public String updateError() {
            String e = content.prefs.getString("updateError", "");
            content.prefs.edit().remove("updateError").apply();
            return e;
        }
        @JavascriptInterface public void installUpdate() {
            runOnUiThread(() -> {
                if (!Updater.ensurePermission(MainActivity.this)) {
                    js("window.App && App.onUpdateProgress('permission', 0, " + JSONObject.quote("İzin ekranında İvedilikle için \"Bu kaynaktan izin ver\" seçeneğini aç, sonra geri dönüp Güncelle'ye tekrar bas.") + ")");
                    return;
                }
                String url;
                try { url = new JSONObject(content.appUpdate()).getString("url"); } catch (Exception e) { return; }
                new Thread(() -> Updater.downloadAndInstall(MainActivity.this, url, (state, pct, msg) ->
                    js("window.App && App.onUpdateProgress(" + JSONObject.quote(state) + "," + pct + "," + JSONObject.quote(msg) + ")"))).start();
            });
        }
        @JavascriptInterface public void sync() {
            new Thread(() -> {
                // Uygulama açıkken bildirim yerine uygulama içi "Güncel" rozeti gösterilir.
                JSONObject r = content.sync();
                js("window.App && App.onSync(" + r.toString() + ")");
            }).start();
        }
    }

    @Override
    protected void onDestroy() {
        if (tts != null) tts.shutdown();
        super.onDestroy();
    }
}
