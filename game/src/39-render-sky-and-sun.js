// Dawn sky — or, inverted, a sea overhead and sky under the keel.
KP.drawSky = (c, W, H, F, t) => {
  const inv = F && F.inverted, horizon = H * 0.56;
  const g = c.createLinearGradient(0, 0, 0, H);
  if (!inv) { g.addColorStop(0, '#1d3a5f'); g.addColorStop(0.42, '#7a6a8f');
    g.addColorStop(0.56, '#e8906a'); g.addColorStop(0.58, '#2e5f74'); g.addColorStop(1, '#17384a'); }
  else { g.addColorStop(0, '#12303f'); g.addColorStop(0.4, '#2e5f74');
    g.addColorStop(0.56, '#e8906a'); g.addColorStop(0.58, '#7a6a8f'); g.addColorStop(1, '#1d3a5f'); }
  c.fillStyle = g; c.fillRect(0, 0, W, H);
  // sun low over the Narrows (moon-pale when inverted)
  const sx = W * 0.72, sy = inv ? H * 0.82 : H * 0.47;
  const sg = c.createRadialGradient(sx, sy, 4, sx, sy, 150);
  sg.addColorStop(0, inv ? 'rgba(220,230,255,0.95)' : 'rgba(255,214,150,0.98)');
  sg.addColorStop(0.18, inv ? 'rgba(180,200,240,0.45)' : 'rgba(255,170,100,0.5)');
  sg.addColorStop(1, 'rgba(255,170,100,0)');
  c.fillStyle = sg; c.fillRect(sx - 160, sy - 160, 320, 320);
  c.fillStyle = inv ? '#e8eeff' : '#ffd98f';
  c.beginPath(); c.arc(sx, sy, inv ? 22 : 30, 0, 7); c.fill();
  // stars fade in the upper sky / lower sky when inverted
  c.fillStyle = 'rgba(255,255,255,0.75)';
  const rng = KP.rng(42);
  for (let i = 0; i < 90; i++) { const x = rng() * W, y = rng() * H * 0.4;
    c.globalAlpha = 0.25 + rng() * 0.6; c.fillRect(x, inv ? H - y : y, 2, 2); }
  c.globalAlpha = 1;
  return horizon;
};
