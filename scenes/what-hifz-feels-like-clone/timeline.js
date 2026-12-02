const tl = gsap.timeline({ paused: true });
const world = document.getElementById("camera-world");
const cyclist = document.getElementById("cyclist-rig");
const bikeBody = document.getElementById("bike-body");
const poseUphill = document.getElementById("pose-uphill");
const poseWheelie = document.getElementById("pose-wheelie");
const poseCalm = document.getElementById("pose-calm");
const speedLines = document.getElementById("speed-lines");
const promptBox = document.getElementById("promptBox");
const endCard = document.getElementById("endCard");
const topHeader = document.getElementById("topHeader");

function terrainY(x) {
  if (x <= 1100) return 1240 - ((x - 200) / 900) * 300;
  if (x <= 1540) {
    const u = (x - 1100) / 440;
    return 940 - Math.sin(u * Math.PI) * 35 + u * 5;
  }
  if (x <= 2220) return 945 + ((x - 1540) / 680) * 320;
  if (x <= 2580) {
    const u = (x - 2220) / 360;
    return 1265 + u * 55;
  }
  return 1320;
}

function terrainAngle(x) {
  const dy = terrainY(x + 8) - terrainY(x - 8);
  return Math.atan2(dy, 16) * (180 / Math.PI);
}

const state = { cx: 260, wheelie: 0 };
function syncCyclist() {
  const x = state.cx;
  const y = terrainY(x);
  const ang = terrainAngle(x);
  cyclist.setAttribute("transform", `translate(${x.toFixed(1)}, ${y.toFixed(1)}) rotate(${ang.toFixed(2)})`);
  gsap.set(bikeBody, { rotation: -state.wheelie });
}
syncCyclist();

// 0.0 -> 3.5s: Uphill climb (JUZ 1 -> JUZ 2)
tl.to(state, { cx: 1120, duration: 3.5, ease: "sine.inOut", onUpdate: syncCyclist }, 0.0);
tl.fromTo(world, { x: 240, y: -120, scale: 1.0 }, { x: -580, y: 120, scale: 1.0, duration: 3.5, ease: "sine.inOut" }, 0.0);

// 3.5 -> 6.2s: Downhill wheelie (JUZ 27 -> JUZ 29 -> JUZ 30)
tl.set(poseUphill, { opacity: 0 }, 3.6);
tl.set(poseWheelie, { opacity: 1 }, 3.6);
tl.to(speedLines, { opacity: 0.75, duration: 0.25 }, 3.7);
tl.to(state, { cx: 2280, wheelie: 26, duration: 2.7, ease: "power1.inOut", onUpdate: syncCyclist }, 3.5);
tl.to(world, { x: -1720, y: -100, duration: 2.7, ease: "power1.inOut" }, 3.5);

// 6.2 -> 7.4s: Flat plateau (HAFIZ! -> stop before cliff)
tl.to(speedLines, { opacity: 0, duration: 0.2 }, 6.1);
tl.set(poseWheelie, { opacity: 0 }, 6.2);
tl.set(poseCalm, { opacity: 1 }, 6.2);
tl.to(state, { cx: 2790, wheelie: 0, duration: 1.2, ease: "power2.out", onUpdate: syncCyclist }, 6.2);
tl.to(world, { x: -2220, y: -120, duration: 1.2, ease: "power2.out" }, 6.2);

// 7.4 -> 9.6s: Dramatic Camera Zoom-Out revealing towering REVISION wall
tl.to(topHeader, { opacity: 0, duration: 0.5 }, 7.4);
tl.to(world, { x: -130, y: 290, scale: 0.28, duration: 1.65, ease: "power3.inOut" }, 7.4);
tl.fromTo(promptBox, { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.6, ease: "power2.out" }, 8.35);

// 9.6 -> 11.5s: End Card
tl.to(promptBox, { opacity: 0, duration: 0.4 }, 9.7);
tl.to(endCard, { opacity: 1, duration: 0.65, ease: "power2.out" }, 9.8);

window.__seek = (sec) => {
  tl.seek(sec, false);
};
window.__seek(0);
