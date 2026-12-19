// Boot: counts, stage fit, shot or cover, fixed-step loop.
KP.boot = () => {
  KP.paintCounts(); KP.fitStage(); KP.syncMute();
  const next = KP.nextLeg(); KP.G.selSortie = next.s; KP.G.selLeg = next.l;
  if (!KP.applyShot()) KP.renderScreen();
  const canvas = document.getElementById('scene');
  const ctx = canvas.getContext('2d');
  let last = performance.now();
  const frame = (now) => {
    const dt = Math.min(0.05, (now - last) / 1000); last = now;
    KP.G.time += dt;
    if (KP.G.screen === 'flight') { KP.stepFlight(dt); KP.syncHud(); }
    KP.drawScene(ctx, canvas.width, canvas.height, KP.G.time);
    requestAnimationFrame(frame);
  };
  requestAnimationFrame(frame);
};
window.addEventListener('DOMContentLoaded', KP.boot);
