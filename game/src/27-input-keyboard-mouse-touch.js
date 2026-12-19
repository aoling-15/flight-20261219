// One action layer for keyboard, mouse drag and touch buttons.
KP.keys = new Set(); KP.mouseSteer = null;
KP.input = () => {
  const k = KP.keys;
  let roll = (k.has('arrowright') || k.has('d') ? 1 : 0) - (k.has('arrowleft') || k.has('a') ? 1 : 0);
  let pitch = (k.has('arrowup') || k.has('w') ? 1 : 0) - (k.has('arrowdown') || k.has('s') ? 1 : 0);
  if (KP.mouseSteer) { roll += KP.mouseSteer.x; pitch += KP.mouseSteer.y; }
  return { roll: KP.clamp(roll, -1, 1), pitch: KP.clamp(pitch, -1, 1),
    throttleUp: k.has('r') || k.has('=') || k.has('+'), throttleDown: k.has('f') || k.has('-') };
};
window.addEventListener('keydown', (e) => {
  const key = e.key.toLowerCase();
  if (['arrowup','arrowdown','arrowleft','arrowright',' '].includes(key)) e.preventDefault();
  KP.keys.add(key); KP.audio.ensure();
  if (key === 'm') { KP.audio.muted = !KP.audio.muted; KP.syncMute(); }
  if (key === 'c' && KP.G.screen === 'flight') KP.G.cockpit = !KP.G.cockpit;
  if (key === 'p' && KP.G.screen === 'flight') KP.G.paused = !KP.G.paused;
  if (key === 'tab') { e.preventDefault(); KP.toggleCodex(); }
  if (KP.G.decision) { if (key === '1') KP.chooseDivert(); if (key === '2') KP.choosePush(); }
});
window.addEventListener('keyup', (e) => KP.keys.delete(e.key.toLowerCase()));
