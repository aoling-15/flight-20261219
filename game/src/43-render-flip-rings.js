// Next three rings ahead, growing as they close; the active ring is gold,
// the one after teal. Offset from centre is the steering error to null.
KP.drawRings = (c, W, H, F, t) => {
  if (!F || F.phase !== 'rings') return;
  for (let k = 2; k >= 0; k--) {
    const idx = F.ringIdx + k, ring = F.leg.rings[idx];
    if (!ring) continue;
    const prog = k === 0 ? F.ringDist : -k * 0.55;
    const scale = KP.lerp(0.16, 1.15, Math.max(0, prog));
    const cx = W / 2 + (ring.x - F.x) * W * 0.34 * (1.25 - scale * 0.55);
    const cy = H * 0.46 - (ring.alt - F.alt) / 900 * H * 0.3 * (1.25 - scale * 0.55)
      * (F.inverted ? -1 : 1);
    const r = 128 * scale;
    c.save(); c.translate(cx, cy);
    c.strokeStyle = k === 0 ? '#ffd166' : 'rgba(94,220,205,0.75)';
    c.lineWidth = Math.max(3, 13 * scale);
    c.shadowColor = k === 0 ? '#ffb703' : '#2ec4b6'; c.shadowBlur = 22 * scale;
    c.beginPath(); c.ellipse(0, 0, r, r * 0.92, 0, 0, 7); c.stroke();
    c.shadowBlur = 0; c.strokeStyle = 'rgba(255,255,255,0.85)'; c.lineWidth = 2;
    c.beginPath(); c.ellipse(0, 0, r * 0.86, r * 0.79, 0, 0, 7); c.stroke();
    // chevrons point the flip direction
    c.fillStyle = k === 0 ? '#ffd166' : 'rgba(94,220,205,0.8)';
    c.font = '700 ' + Math.max(11, 22 * scale) + 'px system-ui'; c.textAlign = 'center';
    c.fillText(F.inverted ? '▲ FLIP' : '▼ FLIP', 0, -r - 12 * scale);
    c.fillText(String(idx + 1), 0, r + 26 * scale);
    c.restore();
  }
  c.textAlign = 'left';
};
