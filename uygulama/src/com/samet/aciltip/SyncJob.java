package com.samet.aciltip;

import android.app.job.JobParameters;
import android.app.job.JobService;

import org.json.JSONObject;

public class SyncJob extends JobService {
    @Override
    public boolean onStartJob(final JobParameters params) {
        new Thread(() -> {
            Content c = new Content(this);
            JSONObject r = c.sync();
            if (r.optBoolean("ok")) c.notifyChanges(r.optJSONArray("changes"));
            jobFinished(params, false);
        }).start();
        return true;
    }

    @Override
    public boolean onStopJob(JobParameters params) {
        return true;
    }
}
