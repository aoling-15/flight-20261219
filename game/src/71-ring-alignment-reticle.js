// Reticle: where the plane is pointed vs where the ring wants it.
const _scene71 = KP.drawScene;
KP.drawScene = (c, W, H, t) => { _scene71(c, W, H, t);
  const F = KP.G.F; if (!F || KP.G.screen !== 'flight' || F.phase !== 'rings') return;
  const ring = F.leg.rings[F.ringIdx]; if (!ring) return;
  const dx = ring.x - F.x, dalt = ring.alt - F.alt;
  const aligned = Math.abs(dx) < 0.36 && Math.abs(dalt) < 360;
  c.strokeStyle = aligned ? '#7ee0a3' : 'rgba(255,209,102,0.9)'; c.lineWidth = 2.5;
  c.beginPath(); c.arc(W/2, H * 0.46, 26, 0, 7); c.stroke();
  c.beginPath(); c.moveTo(W/2 - 40, H * 0.46); c.lineTo(W/2 - 14, H * 0.46);
  c.moveTo(W/2 + 14, H * 0.46); c.lineTo(W/2 + 40, H * 0.46); c.stroke();
  c.fillStyle = aligned ? '#7ee0a3' : '#ffd166'; c.font = '700 14px system-ui'; c.textAlign = 'center';
  c.fillText(aligned ? 'ON THE RING LINE' :
    (dx > 0.1 ? 'ring right →' : dx < -0.1 ? '← ring left' : '') +
    (dalt > 180 ? ' · climb' : dalt < -180 ? ' · descend' : ''), W/2, H * 0.46 + 52);
  c.textAlign = 'left';
};
