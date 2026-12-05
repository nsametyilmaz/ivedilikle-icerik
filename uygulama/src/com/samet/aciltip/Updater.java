package com.samet.aciltip;

import android.app.Activity;
import android.app.PendingIntent;
import android.content.BroadcastReceiver;
import android.content.Context;
import android.content.Intent;
import android.content.pm.PackageInstaller;
import android.net.Uri;
import android.os.Build;
import android.provider.Settings;

import java.io.File;
import java.io.FileInputStream;
import java.io.FileOutputStream;
import java.io.InputStream;
import java.io.OutputStream;
import java.net.HttpURLConnection;
import java.net.URL;

/** Yeni APK'yı indirir ve Android'in kurulum onay ekranını açar (PackageInstaller oturumu). */
public class Updater {
    public interface Progress { void on(String state, int percent, String message); }

    /** Uygulamanın paket kurma izni yoksa ilgili ayar ekranını açar ve false döner. */
    public static boolean ensurePermission(Activity a) {
        if (a.getPackageManager().canRequestPackageInstalls()) return true;
        Intent i = new Intent(Settings.ACTION_MANAGE_UNKNOWN_APP_SOURCES, Uri.parse("package:" + a.getPackageName()));
        try { a.startActivity(i); } catch (Exception ignored) { }
        return false;
    }

    private static HttpURLConnection open(String url) throws Exception {
        // GitHub sürüm dosyaları başka bir alana yönlendirir; yönlendirmeleri elle izle.
        for (int hop = 0; hop < 6; hop++) {
            HttpURLConnection c = (HttpURLConnection) new URL(url).openConnection();
            c.setInstanceFollowRedirects(false);
            c.setConnectTimeout(15000);
            c.setReadTimeout(30000);
            int code = c.getResponseCode();
            if (code >= 300 && code < 400) {
                String loc = c.getHeaderField("Location");
                c.disconnect();
                url = new URL(new URL(url), loc).toString();
                continue;
            }
            if (code != 200) { c.disconnect(); throw new Exception("İndirme hatası: HTTP " + code); }
            return c;
        }
        throw new Exception("Çok fazla yönlendirme");
    }

    public static void downloadAndInstall(Context ctx, String url, Progress p) {
        try {
            File f = new File(ctx.getCacheDir(), "update.apk");
            HttpURLConnection c = open(url);
            long total = c.getContentLengthLong();
            try (InputStream in = c.getInputStream(); OutputStream out = new FileOutputStream(f)) {
                byte[] buf = new byte[32768];
                long done = 0; int n, last = -1;
                while ((n = in.read(buf)) > 0) {
                    out.write(buf, 0, n);
                    done += n;
                    int pct = total > 0 ? (int) (done * 100 / total) : -1;
                    if (pct != last) { last = pct; p.on("downloading", pct, "İndiriliyor"); }
                }
            } finally { c.disconnect(); }

            p.on("installing", 100, "Kurulum onayı bekleniyor");
            PackageInstaller pi = ctx.getPackageManager().getPackageInstaller();
            PackageInstaller.SessionParams sp = new PackageInstaller.SessionParams(PackageInstaller.SessionParams.MODE_FULL_INSTALL);
            sp.setAppPackageName(ctx.getPackageName());
            if (Build.VERSION.SDK_INT >= 31) sp.setRequireUserAction(PackageInstaller.SessionParams.USER_ACTION_NOT_REQUIRED);
            int id = pi.createSession(sp);
            try (PackageInstaller.Session s = pi.openSession(id)) {
                try (InputStream in = new FileInputStream(f); OutputStream out = s.openWrite("base.apk", 0, f.length())) {
                    byte[] buf = new byte[65536]; int n;
                    while ((n = in.read(buf)) > 0) out.write(buf, 0, n);
                    s.fsync(out);
                }
                Intent cb = new Intent(ctx, InstallReceiver.class);
                int flags = PendingIntent.FLAG_UPDATE_CURRENT | (Build.VERSION.SDK_INT >= 31 ? PendingIntent.FLAG_MUTABLE : 0);
                PendingIntent pend = PendingIntent.getBroadcast(ctx, 3, cb, flags);
                s.commit(pend.getIntentSender());
            }
        } catch (Exception e) {
            p.on("error", 0, e.getMessage() == null ? e.getClass().getSimpleName() : e.getMessage());
        }
    }

    /** PackageInstaller sonucu: kullanıcı onayı gerekiyorsa sistem ekranını aç. */
    public static class InstallReceiver extends BroadcastReceiver {
        @Override
        public void onReceive(Context ctx, Intent intent) {
            int status = intent.getIntExtra(PackageInstaller.EXTRA_STATUS, PackageInstaller.STATUS_FAILURE);
            if (status == PackageInstaller.STATUS_PENDING_USER_ACTION) {
                Intent confirm = intent.getParcelableExtra(Intent.EXTRA_INTENT);
                if (confirm != null) {
                    confirm.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK);
                    ctx.startActivity(confirm);
                }
            } else if (status != PackageInstaller.STATUS_SUCCESS) {
                String msg = intent.getStringExtra(PackageInstaller.EXTRA_STATUS_MESSAGE);
                ctx.getSharedPreferences("aciltip", Context.MODE_PRIVATE).edit()
                    .putString("updateError", "Kurulum tamamlanmadı" + (msg != null ? ": " + msg : "")).apply();
            }
        }
    }
}
