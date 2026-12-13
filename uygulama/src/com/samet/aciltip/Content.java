package com.samet.aciltip;

import android.Manifest;
import android.app.Notification;
import android.app.NotificationChannel;
import android.app.NotificationManager;
import android.app.PendingIntent;
import android.app.job.JobInfo;
import android.app.job.JobScheduler;
import android.content.ComponentName;
import android.content.Context;
import android.content.Intent;
import android.content.SharedPreferences;
import android.content.pm.PackageManager;
import android.os.Build;

import org.json.JSONArray;
import org.json.JSONObject;

import java.io.ByteArrayOutputStream;
import java.io.File;
import java.io.FileOutputStream;
import java.io.InputStream;
import java.net.HttpURLConnection;
import java.net.URL;
import java.nio.charset.StandardCharsets;
import java.util.HashSet;
import java.util.Set;

/**
 * İçerik deposu. Önce indirilen kopya (filesDir/content), yoksa APK içindeki gömülü kopya (assets/content) okunur.
 * Sunucudaki yapı: index.json + topics/<id>.json (+ isteğe bağlı images/...).
 */
public class Content {
    public static final String CHANNEL = "updates";
    private static final Object LOCK = new Object();

    private final Context ctx;
    private final File dir;
    public final SharedPreferences prefs;

    public Content(Context c) {
        ctx = c.getApplicationContext();
        dir = new File(ctx.getFilesDir(), "content");
        prefs = ctx.getSharedPreferences("aciltip", Context.MODE_PRIVATE);
        dropOldDownloads();
    }

    // ---------- okuma ----------

    private static String readAll(InputStream in) throws Exception {
        try (InputStream i = in) {
            ByteArrayOutputStream bo = new ByteArrayOutputStream();
            byte[] buf = new byte[16384];
            int n;
            while ((n = i.read(buf)) > 0) bo.write(buf, 0, n);
            return bo.toString("UTF-8");
        }
    }

    private String asset(String path) {
        try { return readAll(ctx.getAssets().open("content/" + path)); } catch (Exception e) { return null; }
    }

    public String read(String path) {
        if (path.contains("..")) return null;
        File f = new File(dir, path);
        if (f.exists()) {
            try { return readAll(new java.io.FileInputStream(f)); } catch (Exception ignored) { }
        }
        return asset(path);
    }

    /** APK yeni (daha yüksek contentVersion'lı) gömülü içerikle geldiyse eski indirilenleri sil. */
    private void dropOldDownloads() {
        try {
            File local = new File(dir, "index.json");
            if (!local.exists()) return;
            int bundled = new JSONObject(asset("index.json")).optInt("contentVersion");
            int downloaded = new JSONObject(read("index.json")).optInt("contentVersion");
            if (bundled > downloaded) deleteRec(dir);
        } catch (Exception ignored) { }
    }

    private static void deleteRec(File f) {
        File[] kids = f.listFiles();
        if (kids != null) for (File k : kids) deleteRec(k);
        f.delete();
    }

    // ---------- ayarlar ----------

    public String baseUrl() {
        String b = prefs.getString("baseUrl", "").trim();
        if (b.isEmpty()) b = Config.CONTENT_BASE_URL;
        while (b.endsWith("/")) b = b.substring(0, b.length() - 1);
        return b;
    }

    public Set<String> unread() {
        Set<String> s = new HashSet<>();
        try {
            JSONArray a = new JSONArray(prefs.getString("unread", "[]"));
            for (int i = 0; i < a.length(); i++) s.add(a.getString(i));
        } catch (Exception ignored) { }
        return s;
    }

    private void setUnread(Set<String> s) {
        prefs.edit().putString("unread", new JSONArray(s).toString()).apply();
    }

    // ---------- ağ ----------

    private static byte[] fetch(String url, boolean bust) throws Exception {
        String u = bust ? url + (url.contains("?") ? "&" : "?") + "t=" + System.currentTimeMillis() : url;
        HttpURLConnection c = (HttpURLConnection) new URL(u).openConnection();
        c.setConnectTimeout(10000);
        c.setReadTimeout(20000);
        c.setRequestProperty("Cache-Control", "no-cache");
        try {
            int code = c.getResponseCode();
            if (code < 200 || code > 299) throw new Exception("HTTP " + code + " (" + url.substring(url.lastIndexOf('/') + 1) + ")");
            try (InputStream in = c.getInputStream()) {
                ByteArrayOutputStream bo = new ByteArrayOutputStream();
                byte[] buf = new byte[16384];
                int n;
                while ((n = in.read(buf)) > 0) bo.write(buf, 0, n);
                return bo.toByteArray();
            }
        } finally { c.disconnect(); }
    }

    private void writeAtomic(String path, byte[] data) throws Exception {
        File f = new File(dir, path);
        f.getParentFile().mkdirs();
        File tmp = new File(f.getParentFile(), f.getName() + ".tmp");
        try (FileOutputStream o = new FileOutputStream(tmp)) { o.write(data); }
        if (!tmp.renameTo(f)) { f.delete(); tmp.renameTo(f); }
    }

    /** Sunucuyla eşitle. Sonuç JSON: {ok, error, updated:[id], changes:[{id,date,topicId,title,note}]} */
    public JSONObject sync() {
        synchronized (LOCK) {
            JSONObject res = new JSONObject();
            try {
                res.put("ok", false);
                res.put("updated", new JSONArray());
                res.put("changes", new JSONArray());
                String base = baseUrl();
                if (base.isEmpty()) {
                    res.put("error", "İçerik adresi henüz ayarlanmadı");
                    prefs.edit().putString("lastSyncError", res.getString("error")).apply();
                    return res;
                }
                byte[] remoteBytes = fetch(base + "/index.json", true);
                JSONObject remote = new JSONObject(new String(remoteBytes, StandardCharsets.UTF_8));
                JSONObject local = new JSONObject(read("index.json"));

                java.util.Map<String, Integer> localVer = new java.util.HashMap<>();
                JSONArray lt = local.optJSONArray("topics");
                for (int i = 0; lt != null && i < lt.length(); i++) {
                    JSONObject t = lt.getJSONObject(i);
                    localVer.put(t.getString("id"), t.optInt("version", 0));
                }

                JSONArray updated = new JSONArray();
                JSONArray rt = remote.optJSONArray("topics");
                for (int i = 0; rt != null && i < rt.length(); i++) {
                    JSONObject t = rt.getJSONObject(i);
                    if ("planned".equals(t.optString("status", "planned"))) continue;
                    String id = t.getString("id");
                    int lv = localVer.containsKey(id) ? localVer.get(id) : 0;
                    boolean have = read("topics/" + id + ".json") != null;
                    if (t.optInt("version", 0) > lv || !have) {
                        byte[] b = fetch(base + "/topics/" + id + ".json", true);
                        JSONObject parsed = new JSONObject(new String(b, StandardCharsets.UTF_8)); // bozuksa kaydetme
                        downloadImages(base, parsed);
                        writeAtomic("topics/" + id + ".json", b);
                        updated.put(id);
                    }
                }
                writeAtomic("index.json", remoteBytes);
                try {
                    byte[] tz = fetch(base + "/taptaze.json", true);
                    new JSONObject(new String(tz, StandardCharsets.UTF_8)); // bozuksa kaydetme
                    writeAtomic("taptaze.json", tz);
                } catch (Exception ignored) { }

                Set<String> known = new HashSet<>();
                JSONArray lc = local.optJSONArray("changelog");
                for (int i = 0; lc != null && i < lc.length(); i++) known.add(lc.getJSONObject(i).optString("id"));
                JSONArray fresh = new JSONArray();
                JSONArray rc = remote.optJSONArray("changelog");
                Set<String> un = unread();
                for (int i = 0; i < updated.length(); i++) un.add(updated.getString(i));
                for (int i = 0; rc != null && i < rc.length(); i++) {
                    JSONObject c = rc.getJSONObject(i);
                    if (!known.contains(c.optString("id"))) {
                        fresh.put(c);
                        if (!c.optString("topicId").isEmpty()) un.add(c.optString("topicId"));
                    }
                }
                setUnread(un);
                checkAppUpdate(base);
                prefs.edit().putLong("lastSync", System.currentTimeMillis()).putString("lastSyncError", "").apply();
                res.put("ok", true);
                res.put("updated", updated);
                res.put("changes", fresh);
            } catch (Exception e) {
                String m = e.getMessage() == null ? e.getClass().getSimpleName() : e.getMessage();
                prefs.edit().putString("lastSyncError", m).apply();
                try { res.put("error", m); } catch (Exception ignored) { }
            }
            return res;
        }
    }

    /** content/app.json: {versionCode, versionName, url, notes}. Yeni sürüm varsa saklar, bir kez bildirir. */
    private void checkAppUpdate(String base) {
        try {
            JSONObject a = new JSONObject(new String(fetch(base + "/app.json", true), StandardCharsets.UTF_8));
            if (a.optInt("versionCode") > Config.VERSION_CODE && !a.optString("url").isEmpty()) {
                prefs.edit().putString("appUpdate", a.toString()).apply();
                if (prefs.getInt("notifiedAppVer", 0) < a.optInt("versionCode")) {
                    prefs.edit().putInt("notifiedAppVer", a.optInt("versionCode")).apply();
                    notifyAppUpdate(a);
                }
            } else prefs.edit().remove("appUpdate").apply();
        } catch (Exception ignored) { }
    }

    public String appUpdate() {
        try {
            JSONObject a = new JSONObject(prefs.getString("appUpdate", "{}"));
            return a.optInt("versionCode") > Config.VERSION_CODE ? a.toString() : "";
        } catch (Exception e) { return ""; }
    }

    private void notifyAppUpdate(JSONObject a) {
        try {
            if (Build.VERSION.SDK_INT >= 33 &&
                ctx.checkSelfPermission(Manifest.permission.POST_NOTIFICATIONS) != PackageManager.PERMISSION_GRANTED) return;
            ensureChannel(ctx);
            Intent it = new Intent(ctx, MainActivity.class);
            it.setFlags(Intent.FLAG_ACTIVITY_NEW_TASK | Intent.FLAG_ACTIVITY_CLEAR_TOP);
            it.putExtra("screen", "home");
            PendingIntent pi = PendingIntent.getActivity(ctx, 2, it, PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE);
            Notification n = new Notification.Builder(ctx, CHANNEL)
                .setSmallIcon(R.drawable.ic_notif)
                .setContentTitle("İvedilikle " + a.optString("versionName") + " hazır")
                .setContentText(a.optString("notes", "Güncellemek için dokun"))
                .setStyle(new Notification.BigTextStyle().bigText(a.optString("notes", "Güncellemek için dokun")))
                .setContentIntent(pi)
                .setAutoCancel(true)
                .build();
            ctx.getSystemService(NotificationManager.class).notify(43, n);
        } catch (Exception ignored) { }
    }

    private void downloadImages(String base, JSONObject topic) {
        JSONArray secs = topic.optJSONArray("sections");
        for (int i = 0; secs != null && i < secs.length(); i++)
            downloadBlockImages(base, secs.optJSONObject(i).optJSONArray("blocks"));
    }

    /** Açılır alt başlıkların (fold) içindekiler dahil bütün görselleri indirir. */
    private void downloadBlockImages(String base, JSONArray blocks) {
        for (int j = 0; blocks != null && j < blocks.length(); j++) {
            JSONObject b = blocks.optJSONObject(j);
            if (b == null) continue;
            if (b.has("blocks")) downloadBlockImages(base, b.optJSONArray("blocks"));
            if (!"image".equals(b.optString("type"))) continue;
            String src = b.optString("src");
            if (src.isEmpty() || src.startsWith("http") || src.contains("..") || new File(dir, src).exists()) continue;
            try { writeAtomic(src, fetch(base + "/" + src, false)); } catch (Exception ignored) { }
        }
    }

    /** Görsel için WebView'in açabileceği adres. */
    public String imageUrl(String src) {
        File f = new File(dir, src);
        if (f.exists()) return "file://" + f.getAbsolutePath();
        return "file:///android_asset/content/" + src;
    }

    // ---------- bildirim ve zamanlama ----------

    public static void ensureChannel(Context ctx) {
        NotificationManager nm = ctx.getSystemService(NotificationManager.class);
        NotificationChannel ch = new NotificationChannel(CHANNEL, "Güncellenenler", NotificationManager.IMPORTANCE_DEFAULT);
        ch.setDescription("Konu ve ilaç sayfaları güncellendiğinde bildirim");
        nm.createNotificationChannel(ch);
    }

    public void notifyChanges(JSONArray changes) {
        try {
            if (changes == null || changes.length() == 0) return;
            if (!prefs.getBoolean("notif", true)) return;
            if (Build.VERSION.SDK_INT >= 33 &&
                ctx.checkSelfPermission(Manifest.permission.POST_NOTIFICATIONS) != PackageManager.PERMISSION_GRANTED) return;
            ensureChannel(ctx);
            Intent it = new Intent(ctx, MainActivity.class);
            it.setFlags(Intent.FLAG_ACTIVITY_NEW_TASK | Intent.FLAG_ACTIVITY_CLEAR_TOP);
            String title, text;
            StringBuilder big = new StringBuilder();
            for (int i = 0; i < changes.length(); i++) {
                JSONObject c = changes.getJSONObject(i);
                if (i > 0) big.append("\n");
                big.append("• ").append(c.optString("title")).append(": ").append(c.optString("note"));
            }
            if (changes.length() == 1) {
                JSONObject c = changes.getJSONObject(0);
                title = c.optString("title");
                text = c.optString("note");
                if (!c.optString("topicId").isEmpty()) it.putExtra("topicId", c.optString("topicId"));
            } else {
                title = changes.length() + " güncelleme var";
                text = big.toString().replace("\n", " ");
                it.putExtra("screen", "updates");
            }
            PendingIntent pi = PendingIntent.getActivity(ctx, 1, it, PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE);
            Notification n = new Notification.Builder(ctx, CHANNEL)
                .setSmallIcon(R.drawable.ic_notif)
                .setContentTitle("Güncellenenler: " + title)
                .setContentText(text)
                .setStyle(new Notification.BigTextStyle().bigText(big.toString()))
                .setContentIntent(pi)
                .setAutoCancel(true)
                .build();
            ctx.getSystemService(NotificationManager.class).notify(42, n);
        } catch (Exception ignored) { }
    }

    /** Android'in izin verdiği en kısa aralıkla (15 dk) arka planda kontrol. */
    public static void schedule(Context ctx) {
        JobScheduler js = ctx.getSystemService(JobScheduler.class);
        if (js.getPendingJob(1) != null) return;
        JobInfo job = new JobInfo.Builder(1, new ComponentName(ctx, SyncJob.class))
            .setPeriodic(15 * 60 * 1000L)
            .setRequiredNetworkType(JobInfo.NETWORK_TYPE_ANY)
            .setPersisted(true)
            .build();
        js.schedule(job);
    }
}
