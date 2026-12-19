// Compose one frame: sky, terrain, storm, rings/runway, plane or cockpit.
KP.drawScene = (c, W, H, t) => {
  const F = KP.G.F;
  c.save();
  if (F && F.shake > 0) c.translate((Math.random() - 0.5) * F.shake * 14, (Math.random() - 0.5) * F.shake * 10);
  const horizon = KP.drawSky(c, W, H, F, t);
  KP.drawTerrain(c, W, H, F, t, horizon);
  KP.drawClouds(c, W, H, F, t);
  KP.drawStormWall(c, W, H, F, t);
  KP.drawRunway(c, W, H, F, t);
  KP.drawRings(c, W, H, F, t);
  if (KP.G.cockpit && KP.G.screen === 'flight') KP.drawCockpit(c, W, H, F, t);
  else KP.drawPlane(c, W, H, F, t);
  c.restore();
  const v = c.createRadialGradient(W/2, H/2, H*0.42, W/2, H/2, H*0.95);
  v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, 'rgba(4,8,16,0.42)');
  c.fillStyle = v; c.fillRect(0, 0, W, H);
};
