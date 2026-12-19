// Cloud decks above and below; fog hazard thickens them.
KP.drawClouds = (c, W, H, F, t) => {
  const fog = F && F.hazard && F.hazard.id === 'fog';
  const puff = (x, y, s, a) => { c.fillStyle = 'rgba(240,238,248,' + a + ')';
    for (const [dx, dy, r] of [[0,0,1],[-0.8,0.12,0.7],[0.8,0.1,0.75],[0.2,-0.28,0.62]]) {
      c.beginPath(); c.ellipse(x + dx * s, y + dy * s, r * s, r * s * 0.42, 0, 0, 7); c.fill(); } };
  for (let i = 0; i < 9; i++) {
    const x = ((i * 251 - t * (16 + i * 3)) % (W + 320) + W + 320) % (W + 320) - 160;
    puff(x, 70 + (i % 4) * 56, 62 + (i % 3) * 26, 0.5);
    puff((x + 420) % (W + 200) - 100, H - 70 - (i % 3) * 36, 54 + (i % 4) * 14, 0.22);
  }
  if (fog) { c.fillStyle = 'rgba(220,224,235,0.42)'; c.fillRect(0, 0, W, H); }
};
