// Runway in perspective with threshold, centreline, approach lights and
// the destination field name; grows through the approach.
KP.drawRunway = (c, W, H, F, t) => {
  if (!F || (F.phase !== 'approach' && F.phase !== 'landed')) return;
  const p = F.phase === 'landed' ? 1 : 1 - F.approach;
  const cx = W / 2 - F.x * W * 0.3, horizon = H * 0.56;
  const nearW = KP.lerp(46, 430, p), farW = KP.lerp(10, 54, p);
  const nearY = KP.lerp(horizon + 60, H + 40, p), farY = KP.lerp(horizon + 8, horizon + 66, p);
  const dir = F.inverted ? -1 : 1;
  c.save(); c.translate(0, F.inverted ? H : 0); c.scale(1, dir);
  c.fillStyle = '#2c3138';
  c.beginPath(); c.moveTo(cx - farW, farY); c.lineTo(cx + farW, farY);
  c.lineTo(cx + nearW, nearY); c.lineTo(cx - nearW, nearY); c.closePath(); c.fill();
  c.strokeStyle = '#f4f1e6'; c.lineWidth = 3;
  c.beginPath(); c.moveTo(cx - farW, farY); c.lineTo(cx - nearW, nearY);
  c.moveTo(cx + farW, farY); c.lineTo(cx + nearW, nearY); c.stroke();
  c.fillStyle = '#f4f1e6';
  for (let i = 0; i < 7; i++) { const q = i / 7, y = KP.lerp(farY, nearY, q * q);
    const w = KP.lerp(3, 15, q); c.fillRect(cx - w / 2, y, w, KP.lerp(4, 34, q)); }
  for (let i = 0; i < 6; i++) c.fillRect(cx - farW + 4 + i * (farW * 2 - 8) / 5 - 3, farY + 3, 6, 14 + p * 22);
  // approach + edge lights
  for (let i = 0; i <= 8; i++) { const q = i / 8, y = KP.lerp(farY, nearY, q * q);
    const w = KP.lerp(farW, nearW, q * q);
    c.fillStyle = Math.floor(t * 2 + i) % 2 ? '#ffd166' : '#ff9f1c';
    c.beginPath(); c.arc(cx - w - 8, y, 3 + q * 4, 0, 7); c.arc(cx + w + 8, y, 3 + q * 4, 0, 7); c.fill(); }
  c.restore();
  c.fillStyle = 'rgba(10,16,26,0.72)';
  const label = F.dest.name.toUpperCase() + ' · ' + F.dest.runwayM + ' m · HDG ' + KP.pad3(F.dest.heading);
  c.font = '700 17px system-ui'; const tw = c.measureText(label).width;
  c.fillRect(cx - tw / 2 - 12, horizon - 44, tw + 24, 30);
  c.fillStyle = '#ffe3a3'; c.textAlign = 'center'; c.fillText(label, cx, horizon - 23);
  c.textAlign = 'left';
};
