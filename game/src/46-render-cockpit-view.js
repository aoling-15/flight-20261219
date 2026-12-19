// Cockpit toggle (C): dashboard silhouette, lit gauges, nose and prop arc.
KP.drawCockpit = (c, W, H, F, t) => {
  if (!F) return;
  c.fillStyle = '#141a24';
  c.beginPath(); c.moveTo(0, H); c.lineTo(0, H * 0.78);
  c.quadraticCurveTo(W * 0.5, H * 0.66, W, H * 0.78); c.lineTo(W, H); c.closePath(); c.fill();
  c.fillStyle = '#8c3b2e';
  c.beginPath(); c.moveTo(W / 2 - 54, H * 0.74); c.quadraticCurveTo(W / 2, H * 0.6, W / 2 + 54, H * 0.74);
  c.lineTo(W / 2 + 70, H * 0.84); c.lineTo(W / 2 - 70, H * 0.84); c.closePath(); c.fill();
  c.strokeStyle = 'rgba(240,245,255,0.4)'; c.lineWidth = 4;
  c.beginPath(); c.ellipse(W / 2, H * 0.63, 150, 26, 0, 0, 7); c.stroke();
  const gauge = (x, y, r, frac, label, col) => {
    c.fillStyle = '#0c1119'; c.beginPath(); c.arc(x, y, r, 0, 7); c.fill();
    c.strokeStyle = '#d9a441'; c.lineWidth = 3; c.stroke();
    const a = Math.PI * 0.75 + KP.clamp(frac, 0, 1) * Math.PI * 1.5;
    c.strokeStyle = col; c.lineWidth = 4; c.beginPath(); c.moveTo(x, y);
    c.lineTo(x + Math.cos(a) * r * 0.78, y + Math.sin(a) * r * 0.78); c.stroke();
    c.fillStyle = '#ffe3a3'; c.font = '700 12px system-ui'; c.textAlign = 'center';
    c.fillText(label, x, y + r * 0.62); c.textAlign = 'left'; };
  gauge(W * 0.3, H * 0.86, 52, F.speed / 110, 'KNOTS', '#ffd166');
  gauge(W * 0.42, H * 0.88, 44, F.alt / 3400, 'ALT ×100', '#7ee0c3');
  gauge(W * 0.58, H * 0.88, 44, F.fuel / F.fuelMax, 'FUEL', '#ff9f6e');
  gauge(W * 0.7, H * 0.86, 52, F.heading / 360, 'HDG ' + KP.pad3(F.heading), '#9fc7ff');
};
