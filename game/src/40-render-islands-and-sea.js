// Recognisable terrain: layered island ridges, lighthouse, harbour lights,
// sea sparkle. Parallax slides with heading and time.
KP.drawTerrain = (c, W, H, F, t, horizon) => {
  const inv = F && F.inverted, dir = inv ? -1 : 1;
  const slide = ((F ? F.heading * 2.2 : t * 14) % 420);
  const ridge = (base, amp, col, seed, speed) => {
    const rng = KP.rng(seed); c.fillStyle = col; c.beginPath();
    c.moveTo(-60, horizon);
    for (let x = -60; x <= W + 60; x += 60) {
      const h = amp * (0.35 + rng() * 0.85) * (0.7 + 0.3 * Math.sin((x + slide * speed) / 260));
      c.lineTo(x, horizon - dir * h);
    }
    c.lineTo(W + 60, horizon); c.closePath(); c.fill();
  };
  ridge(0, 118, inv ? '#31456b' : '#4a4a72', 7, 0.4);
  ridge(0, 74, inv ? '#22344f' : '#2f4457', 13, 0.8);
  // near island with lighthouse and lit windows
  const ix = W * 0.16 - (slide % 180) * 0.4, iy = horizon;
  c.fillStyle = inv ? '#1a2c40' : '#243d33';
  c.beginPath(); c.moveTo(ix - 190, iy); c.quadraticCurveTo(ix, iy - dir * 96, ix + 210, iy);
  c.closePath(); c.fill();
  const lx = ix + 96, ly = iy - dir * 78;
  c.fillStyle = '#e8e2d4'; c.fillRect(lx - 7, Math.min(ly, ly - dir * 54), 14, 54);
  c.fillStyle = '#c94d4d'; c.fillRect(lx - 7, Math.min(ly - dir * 18, ly - dir * 34), 14, 16);
  const beam = c.createRadialGradient(lx, ly - dir * 58, 2, lx, ly - dir * 58, 90);
  beam.addColorStop(0, 'rgba(255,240,180,0.9)'); beam.addColorStop(1, 'rgba(255,240,180,0)');
  c.fillStyle = beam; c.fillRect(lx - 95, ly - dir * 58 - 95, 190, 190);
  c.fillStyle = '#ffd98f';
  const rng = KP.rng(99);
  for (let i = 0; i < 26; i++) c.fillRect(ix - 150 + rng() * 300, iy - dir * (6 + rng() * 34), 3, 3);
  // sea sparkle (above when inverted)
  c.strokeStyle = 'rgba(255,205,150,0.5)'; c.lineWidth = 2;
  for (let i = 0; i < 34; i++) {
    const y = horizon + dir * (14 + ((i * 37 + t * 26) % (H - horizon - 30)));
    const x = (i * 173 + t * 30) % W, len = 18 + (i % 5) * 12;
    c.beginPath(); c.moveTo(x, y); c.lineTo(x + len, y); c.stroke();
  }
};
