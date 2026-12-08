const SHOTS = [{"id": "z_shot_1", "start": 0.0, "end": 1.0, "kind": "video_silent", "motion": "hold", "clipStart": 0.0, "clipEnd": null}, {"id": "z_shot_2", "start": 1.0, "end": 2.0, "kind": "image", "motion": "pan_right", "clipStart": 0.0, "clipEnd": null}, {"id": "z_shot_3", "start": 2.0, "end": 3.0, "kind": "video_silent", "motion": "hold", "clipStart": 0.0, "clipEnd": null}, {"id": "z_shot_4", "start": 3.0, "end": 3.99, "kind": "image", "motion": "push_in", "clipStart": 0.0, "clipEnd": null}, {"id": "z_shot_5", "start": 3.99, "end": 5.1, "kind": "video_silent", "motion": "hold", "clipStart": 0.0, "clipEnd": null}, {"id": "z_shot_6", "start": 5.1, "end": 7.6, "kind": "video_silent", "motion": "hold", "clipStart": 0.0, "clipEnd": null}, {"id": "z_shot_7", "start": 7.6, "end": 9.99, "kind": "image", "motion": "pull_back", "clipStart": 0.0, "clipEnd": null}, {"id": "z_shot_8", "start": 9.99, "end": 12.9, "kind": "video_silent", "motion": "hold", "clipStart": 0.0, "clipEnd": null}, {"id": "z_shot_9", "start": 12.9, "end": 15.99, "kind": "video_silent", "motion": "hold", "clipStart": 0.0, "clipEnd": null}, {"id": "z_shot_10", "start": 15.99, "end": 18.79, "kind": "video_silent", "motion": "hold", "clipStart": 2.0, "clipEnd": null}, {"id": "z_shot_11", "start": 18.79, "end": 21.5, "kind": "image", "motion": "push_in", "clipStart": 0.0, "clipEnd": null}, {"id": "z_shot_12", "start": 21.5, "end": 24.1, "kind": "video_silent", "motion": "hold", "clipStart": 2.0, "clipEnd": null}, {"id": "z_shot_13", "start": 24.1, "end": 26.69, "kind": "image", "motion": "pan_left", "clipStart": 0.0, "clipEnd": null}, {"id": "z_shot_14", "start": 26.69, "end": 29.6, "kind": "video_silent", "motion": "hold", "clipStart": 2.0, "clipEnd": null}, {"id": "z_shot_15", "start": 29.6, "end": 32.5, "kind": "video_silent", "motion": "hold", "clipStart": 2.5, "clipEnd": null}, {"id": "z_shot_16", "start": 32.5, "end": 35.59, "kind": "video_silent", "motion": "hold", "clipStart": 2.5, "clipEnd": null}, {"id": "z_shot_17", "start": 35.59, "end": 38.7, "kind": "video_silent", "motion": "hold", "clipStart": 0.0, "clipEnd": null}, {"id": "z_shot_18", "start": 38.7, "end": 41.8, "kind": "image", "motion": "push_in", "clipStart": 0.0, "clipEnd": null}, {"id": "z_shot_19", "start": 41.8, "end": 44.9, "kind": "image", "motion": "pan_left", "clipStart": 0.0, "clipEnd": null}, {"id": "z_shot_20", "start": 44.9, "end": 48.09, "kind": "image", "motion": "push_in", "clipStart": 0.0, "clipEnd": null}, {"id": "z_shot_21", "start": 48.09, "end": 50.5, "kind": "image", "motion": "pan_right", "clipStart": 0.0, "clipEnd": null}, {"id": "z_shot_22", "start": 50.5, "end": 52.89, "kind": "image", "motion": "push_in", "clipStart": 0.0, "clipEnd": null}, {"id": "z_shot_23", "start": 52.89, "end": 56.0, "kind": "image", "motion": "push_in", "clipStart": 0.0, "clipEnd": null}, {"id": "z_shot_24", "start": 56.0, "end": 59.1, "kind": "video_silent", "motion": "hold", "clipStart": 0.0, "clipEnd": null}, {"id": "z_shot_25", "start": 59.1, "end": 62.3, "kind": "video_silent", "motion": "hold", "clipStart": 3.0, "clipEnd": null}, {"id": "z_shot_26", "start": 62.3, "end": 65.59, "kind": "image", "motion": "pull_back", "clipStart": 0.0, "clipEnd": null}, {"id": "z_shot_27", "start": 65.59, "end": 68.8, "kind": "video_silent", "motion": "hold", "clipStart": 0.0, "clipEnd": null}, {"id": "z_shot_28", "start": 68.8, "end": 72.0, "kind": "image", "motion": "push_in", "clipStart": 0.0, "clipEnd": null}, {"id": "z_shot_29", "start": 72.0, "end": 75.29, "kind": "image", "motion": "pan_left", "clipStart": 0.0, "clipEnd": null}, {"id": "z_shot_30", "start": 75.29, "end": 78.4, "kind": "video_silent", "motion": "hold", "clipStart": 0.0, "clipEnd": null}, {"id": "z_shot_31", "start": 78.4, "end": 83.85, "kind": "video_silent", "motion": "hold", "clipStart": 0.5, "clipEnd": null}];
const CAPTIONS = [{"id": "z_cap_1", "start": 0.0, "end": 1.29}, {"id": "z_cap_2", "start": 1.29, "end": 2.63}, {"id": "z_cap_3", "start": 2.63, "end": 3.63}, {"id": "z_cap_4", "start": 3.63, "end": 4.32}, {"id": "z_cap_5", "start": 4.32, "end": 5.93}, {"id": "z_cap_6", "start": 5.93, "end": 7.6}, {"id": "z_cap_7", "start": 7.6, "end": 9.24}, {"id": "z_cap_8", "start": 9.24, "end": 10.96}, {"id": "z_cap_9", "start": 10.96, "end": 12.17}, {"id": "z_cap_10", "start": 12.17, "end": 13.84}, {"id": "z_cap_11", "start": 13.84, "end": 16.88}, {"id": "z_cap_12", "start": 16.88, "end": 19.65}, {"id": "z_cap_13", "start": 19.65, "end": 21.7}, {"id": "z_cap_14", "start": 21.7, "end": 22.9}, {"id": "z_cap_15", "start": 22.9, "end": 24.67}, {"id": "z_cap_16", "start": 24.67, "end": 26.29}, {"id": "z_cap_17", "start": 26.29, "end": 27.81}, {"id": "z_cap_18", "start": 27.81, "end": 29.08}, {"id": "z_cap_19", "start": 29.08, "end": 30.32}, {"id": "z_cap_20", "start": 30.32, "end": 33.17}, {"id": "z_cap_21", "start": 33.17, "end": 35.59}, {"id": "z_cap_22", "start": 35.59, "end": 36.86}, {"id": "z_cap_23", "start": 36.86, "end": 37.99}, {"id": "z_cap_24", "start": 37.99, "end": 39.15}, {"id": "z_cap_25", "start": 39.15, "end": 40.67}, {"id": "z_cap_26", "start": 40.67, "end": 42.14}, {"id": "z_cap_27", "start": 42.14, "end": 44.33}, {"id": "z_cap_28", "start": 44.33, "end": 46.95}, {"id": "z_cap_29", "start": 46.95, "end": 49.24}, {"id": "z_cap_30", "start": 49.24, "end": 51.93}, {"id": "z_cap_31", "start": 51.93, "end": 53.56}, {"id": "z_cap_32", "start": 53.56, "end": 54.84}, {"id": "z_cap_33", "start": 54.84, "end": 56.0}, {"id": "z_cap_34", "start": 56.0, "end": 57.16}, {"id": "z_cap_35", "start": 57.16, "end": 58.48}, {"id": "z_cap_36", "start": 58.48, "end": 60.17}, {"id": "z_cap_37", "start": 60.17, "end": 63.16}, {"id": "z_cap_38", "start": 63.16, "end": 64.45}, {"id": "z_cap_39", "start": 64.45, "end": 66.25}, {"id": "z_cap_40", "start": 66.25, "end": 67.78}, {"id": "z_cap_41", "start": 67.78, "end": 69.2}, {"id": "z_cap_42", "start": 69.2, "end": 70.72}, {"id": "z_cap_43", "start": 70.72, "end": 72.0}, {"id": "z_cap_44", "start": 72.0, "end": 75.29}, {"id": "z_cap_45", "start": 75.29, "end": 76.84}, {"id": "z_cap_46", "start": 76.84, "end": 78.95}, {"id": "z_cap_47", "start": 78.95, "end": 81.26}, {"id": "z_cap_48", "start": 81.26, "end": 83.85}];
const tl = gsap.timeline({ paused: true });

SHOTS.forEach((s, idx) => {
  const el = document.getElementById(s.id);
  const dur = Math.max(0.25, s.end - s.start);

  // Hard word-cut visibility (Zelva signature fast cut)
  tl.set(el, { autoAlpha: 1 }, s.start);
  if (idx > 0) {
    const prev = document.getElementById(SHOTS[idx - 1].id);
    tl.set(prev, { autoAlpha: 0 }, s.start);
  }

  const media = el.querySelector(".shot-media");
  if (media && s.kind === "image") {
    if (s.motion === "push_in") {
      tl.fromTo(media, { scale: 1.0 }, { scale: 1.08, duration: dur, ease: "none" }, s.start);
    } else if (s.motion === "pull_back") {
      tl.fromTo(media, { scale: 1.09 }, { scale: 1.0, duration: dur, ease: "none" }, s.start);
    } else if (s.motion === "pan_left") {
      tl.fromTo(media, { scale: 1.07, x: 24 }, { scale: 1.07, x: -24, duration: dur, ease: "none" }, s.start);
    } else if (s.motion === "pan_right") {
      tl.fromTo(media, { scale: 1.07, x: -24 }, { scale: 1.07, x: 24, duration: dur, ease: "none" }, s.start);
    }
  }

  const dcard = el.querySelector(".date-card");
  if (dcard) {
    tl.fromTo(dcard, { opacity: 0, y: -12 }, { opacity: 1, y: 0, duration: 0.28, ease: "power2.out" }, s.start + 0.05);
  }
});

CAPTIONS.forEach((c) => {
  const cel = document.getElementById(c.id);
  tl.fromTo(cel, { opacity: 0, scale: 0.94 }, { opacity: 1, scale: 1.0, duration: 0.1, ease: "power2.out" }, c.start);
  tl.set(cel, { opacity: 0 }, c.end);
});

window.tl = tl;
window.__seek = async (sec) => {
  tl.seek(sec, false);
  for (const s of SHOTS) {
    if (sec >= s.start && sec <= s.end && (s.kind === "video_silent" || s.kind === "video_talk")) {
      const el = document.getElementById(s.id);
      const vid = el && el.querySelector("video.shot-media");
      if (vid && Number.isFinite(vid.duration) && vid.duration > 0) {
        if (vid.readyState < 2) {
          await new Promise((res) => {
            vid.addEventListener("loadeddata", res, { once: true });
            setTimeout(res, 800);
          });
        }
        const clipIn = s.clipStart || 0;
        const clipOut = (s.clipEnd && s.clipEnd > clipIn) ? Math.min(s.clipEnd, vid.duration) : vid.duration;
        const span = Math.max(0.2, clipOut - clipIn);
        const localTime = clipIn + ((sec - s.start) % span);
        if (Math.abs(vid.currentTime - localTime) > 0.015) {
          vid.currentTime = localTime;
          await new Promise((res) => {
            const onSeeked = () => { vid.removeEventListener("seeked", onSeeked); res(); };
            vid.addEventListener("seeked", onSeeked, { once: true });
            setTimeout(res, 600);
          });
        }
      }
    }
  }
};
