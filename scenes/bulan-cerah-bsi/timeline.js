const SHOTS = [{"id": "z_shot_1", "start": 0.0, "end": 1.76, "kind": "image", "motion": "push_in", "clipStart": 0.0, "clipEnd": null}, {"id": "z_shot_2", "start": 1.76, "end": 3.5, "kind": "image", "motion": "pan_right", "clipStart": 0.0, "clipEnd": null}, {"id": "z_shot_3", "start": 3.5, "end": 5.09, "kind": "image", "motion": "pull_back", "clipStart": 0.0, "clipEnd": null}, {"id": "z_shot_4", "start": 5.09, "end": 8.08, "kind": "image", "motion": "pan_left", "clipStart": 0.0, "clipEnd": null}, {"id": "z_shot_5", "start": 8.08, "end": 11.23, "kind": "image", "motion": "push_in", "clipStart": 0.0, "clipEnd": null}, {"id": "z_shot_6", "start": 11.23, "end": 14.12, "kind": "image", "motion": "pan_right", "clipStart": 0.0, "clipEnd": null}, {"id": "z_shot_7", "start": 14.12, "end": 17.02, "kind": "image", "motion": "pull_back", "clipStart": 0.0, "clipEnd": null}, {"id": "z_shot_8", "start": 17.02, "end": 20.31, "kind": "image", "motion": "pan_left", "clipStart": 0.0, "clipEnd": null}, {"id": "z_shot_9", "start": 20.31, "end": 23.36, "kind": "image", "motion": "push_in", "clipStart": 0.0, "clipEnd": null}, {"id": "z_shot_10", "start": 23.36, "end": 26.26, "kind": "image", "motion": "pan_right", "clipStart": 0.0, "clipEnd": null}, {"id": "z_shot_11", "start": 26.26, "end": 30.13, "kind": "image", "motion": "pull_back", "clipStart": 0.0, "clipEnd": null}, {"id": "z_shot_12", "start": 30.13, "end": 33.62, "kind": "image", "motion": "pan_left", "clipStart": 0.0, "clipEnd": null}, {"id": "z_shot_13", "start": 33.62, "end": 37.75, "kind": "image", "motion": "push_in", "clipStart": 0.0, "clipEnd": null}, {"id": "z_shot_14", "start": 37.75, "end": 44.07, "kind": "image", "motion": "pan_right", "clipStart": 0.0, "clipEnd": null}, {"id": "z_shot_15", "start": 44.07, "end": 52.02, "kind": "image", "motion": "pull_back", "clipStart": 0.0, "clipEnd": null}, {"id": "z_shot_16", "start": 52.02, "end": 61.97, "kind": "image", "motion": "pan_left", "clipStart": 0.0, "clipEnd": null}];
const CAPTIONS = [{"id": "z_cap_1", "start": 0.0, "end": 2.11}, {"id": "z_cap_2", "start": 2.11, "end": 4.1}, {"id": "z_cap_3", "start": 4.1, "end": 5.55}, {"id": "z_cap_4", "start": 5.55, "end": 6.85}, {"id": "z_cap_5", "start": 6.85, "end": 8.08}, {"id": "z_cap_6", "start": 8.08, "end": 9.36}, {"id": "z_cap_7", "start": 9.36, "end": 10.64}, {"id": "z_cap_8", "start": 10.64, "end": 11.99}, {"id": "z_cap_9", "start": 11.99, "end": 13.27}, {"id": "z_cap_10", "start": 13.27, "end": 14.62}, {"id": "z_cap_11", "start": 14.62, "end": 16.02}, {"id": "z_cap_12", "start": 16.02, "end": 17.66}, {"id": "z_cap_13", "start": 17.66, "end": 19.78}, {"id": "z_cap_14", "start": 19.78, "end": 21.94}, {"id": "z_cap_15", "start": 21.94, "end": 23.64}, {"id": "z_cap_16", "start": 23.64, "end": 25.04}, {"id": "z_cap_17", "start": 25.04, "end": 27.34}, {"id": "z_cap_18", "start": 27.34, "end": 29.38}, {"id": "z_cap_19", "start": 29.38, "end": 31.06}, {"id": "z_cap_20", "start": 31.06, "end": 32.53}, {"id": "z_cap_21", "start": 32.53, "end": 34.28}, {"id": "z_cap_22", "start": 34.28, "end": 35.78}, {"id": "z_cap_23", "start": 35.78, "end": 37.75}, {"id": "z_cap_24", "start": 37.75, "end": 39.33}, {"id": "z_cap_25", "start": 39.33, "end": 41.01}, {"id": "z_cap_26", "start": 41.01, "end": 42.39}, {"id": "z_cap_27", "start": 42.39, "end": 44.07}, {"id": "z_cap_28", "start": 44.07, "end": 45.23}, {"id": "z_cap_29", "start": 45.23, "end": 46.55}, {"id": "z_cap_30", "start": 46.55, "end": 48.21}, {"id": "z_cap_31", "start": 48.21, "end": 49.62}, {"id": "z_cap_32", "start": 49.62, "end": 51.03}, {"id": "z_cap_33", "start": 51.03, "end": 52.85}, {"id": "z_cap_34", "start": 52.85, "end": 54.51}, {"id": "z_cap_35", "start": 54.51, "end": 56.28}, {"id": "z_cap_36", "start": 56.28, "end": 58.65}, {"id": "z_cap_37", "start": 58.65, "end": 60.79}, {"id": "z_cap_38", "start": 60.79, "end": 61.97}];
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
