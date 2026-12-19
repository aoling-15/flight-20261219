// Mouse drag steers: horizontal banks, vertical pitches.
(() => {
  let drag = null;
  window.addEventListener('pointerdown', (e) => {
    if (KP.G.screen !== 'flight' || e.target.closest('button,input,.panel')) return;
    drag = { x: e.clientX, y: e.clientY }; KP.audio.ensure();
  });
  window.addEventListener('pointermove', (e) => {
    if (!drag) return;
    KP.mouseSteer = { x: KP.clamp((e.clientX - drag.x) / 130, -1, 1),
      y: KP.clamp((drag.y - e.clientY) / 130, -1, 1) };
  });
  window.addEventListener('pointerup', () => { drag = null; KP.mouseSteer = null; });
})();
