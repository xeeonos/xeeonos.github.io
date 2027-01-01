// Recordings play only while they are on screen; with "reduce motion" they
// stay still and show the player's controls.
const still = matchMedia("(prefers-reduced-motion: reduce)").matches;
const videos = document.querySelectorAll("video");

// The gesture in the recordings: [second, how far the fingers have gone].
// Same table as record/video.py, so the touchpad below matches the screen.
const path = [[0, 0], [.9, 0], [1.9, .42], [2.4, .42], [2.9, .25], [4, 1], [5.2, 1], [6.4, 0], [7.2, 0]];
function progress(t) {
  for (let i = 1; i < path.length; i++) {
    const [a, x] = path[i - 1], [b, y] = path[i];
    if (t <= b) {
      const u = (t - a) / (b - a);
      return x + (y - x) * u * u * (3 - 2 * u);
    }
  }
  return 0;
}
const touching = t => (t > .6 && t < 4.2) || (t > 4.95 && t < 6.6);

function follow(video, pad) {
  const side = pad.dataset.pad === "side";
  const step = () => {
    const t = video.currentTime, p = progress(t);
    for (const dot of pad.children) {
      dot.style.transform = side ? `translateX(${22 - 44 * p}px)` : `translateY(${22 - 44 * p}px)`;
      dot.style.opacity = touching(t) ? 1 : 0;
    }
    if (!video.paused) requestAnimationFrame(step);
  };
  video.addEventListener("play", step);
}

const seen = new IntersectionObserver(entries => {
  for (const {target, isIntersecting} of entries) {
    if (isIntersecting) target.play().catch(() => { target.controls = true; });
    else target.pause();
  }
}, {threshold: .25});
for (const v of videos) {
  const pad = v.closest("figure")?.querySelector(".pad");
  if (pad) follow(v, pad);
  if (still) v.controls = true;
  else seen.observe(v);
}
