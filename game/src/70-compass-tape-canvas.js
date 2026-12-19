// Compass tape across the top of the flight view.
const _scene70 = KP.drawScene;
KP.drawScene = (c, W, H, t) => { _scene70(c, W, H, t);
  const F = KP.G.F; if (!F || KP.G.screen !== 'flight') return;
  c.fillStyle = 'rgba(8,14,24,0.66)'; c.fillRect(W/2 - 230, 132, 460, 28);
  c.font = '700 14px system-ui'; c.textAlign = 'center';
  for (let d = -60; d <= 60; d += 15) {
    const hdg = ((F.heading + d) % 360 + 360) % 360;
    const label = hdg === 0 ? 'N' : hdg === 90 ? 'E' : hdg === 180 ? 'S' : hdg === 270 ? 'W' : KP.pad3(hdg);
    c.fillStyle = d === 0 ? '#ffd166' : 'rgba(235,240,250,0.8)';
    c.fillText(label, W/2 + d * 3.6, 151);
  }
  c.fillStyle = '#ffd166'; c.beginPath();
  c.moveTo(W/2 - 7, 163); c.lineTo(W/2 + 7, 163); c.lineTo(W/2, 173); c.fill();
  c.textAlign = 'left';
};
