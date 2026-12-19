// The closing front: a dark wall eating the left of the sky, rain at its edge.
KP.drawStormWall = (c, W, H, F, t) => {
  const storm = F ? F.storm : 0.34;
  const edge = W * (0.02 + storm * 0.34);
  const g = c.createLinearGradient(0, 0, edge + 190, 0);
  g.addColorStop(0, 'rgba(16,20,34,0.96)'); g.addColorStop(0.72, 'rgba(30,36,56,0.82)');
  g.addColorStop(1, 'rgba(30,36,56,0)');
  c.fillStyle = g; c.fillRect(0, 0, edge + 200, H);
  c.fillStyle = 'rgba(24,30,48,0.9)';
  for (let i = 0; i < 16; i++) {
    const y = (i * 61 + Math.sin(t * 0.7 + i) * 14) % H;
    c.beginPath(); c.ellipse(edge - 30 + Math.sin(i * 2.4) * 46, y, 96, 44, 0, 0, 7); c.fill();
  }
  // rain streaks near the edge + occasional lightning sheet
  c.strokeStyle = 'rgba(190,210,240,0.55)'; c.lineWidth = 1.6;
  for (let i = 0; i < 70; i++) {
    const x = (i * 47 + t * 320) % (edge + 150), y = (i * 89 + t * 520) % H;
    c.beginPath(); c.moveTo(x, y); c.lineTo(x - 7, y + 24); c.stroke();
  }
  if (Math.sin(t * 2.7) > 0.985) { c.fillStyle = 'rgba(220,230,255,0.28)'; c.fillRect(0, 0, edge + 160, H); }
  c.fillStyle = 'rgba(255,220,170,0.92)'; c.font = '700 15px system-ui';
  c.fillText('◀ STORM FRONT CLOSING', 18, 66);
};
