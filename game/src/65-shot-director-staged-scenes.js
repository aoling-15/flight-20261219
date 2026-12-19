// Shot director: deterministic staged scenes for screenshots.
// ?shot=cover|flight|storm|debrief|codex
KP.applyShot = () => { KP.G.shotMode = true;
  const shot = new URLSearchParams(location.search).get('shot');
  if (!shot) return false;
  KP.save.scrip = Math.max(KP.save.scrip, 260);
  if (shot === 'cover') { KP.G.screen = 'cover'; }
  if (shot === 'codex') { KP.G.screen = 'codex'; KP.G.prevScreen = 'cover'; }
  if (shot === 'flight' || shot === 'storm' || shot === 'debrief') {
    KP.launch(4, 1);
    const F = KP.G.F;
    F.hits = 3; F.flips = 3; F.inverted = true; F.ringIdx = 3; F.ringDist = 0.55;
    F.leg.rings[0].hit = true; F.leg.rings[1].hit = true; F.leg.rings[2].hit = true;
    F.x = F.leg.rings[3].x - 0.12; F.alt = F.leg.rings[3].alt + 90;
    F.bank = 0.42; F.speed = 71; F.fuel = 46; F.hull = 86; F.time = 154;
    F.storm = shot === 'storm' ? 0.78 : 0.46;
    KP.banner('RING 3 — WORLD INVERTED · pitch sense flipped', 99);
    KP.record('Ring 3 hit — inverted'); KP.record('Icing struck (storm kit blunted it)');
    if (shot === 'storm') { F.decisionDone = true; KP.G.decision = true; }
    if (shot === 'debrief') {
      F.inverted = false; F.hits = 7; F.misses = 1; F.flips = 7; F.fuel = 19; F.hull = 91;
      F.grade = { score: 92, grade: 'S', centreM: 3, sink: 118 };
      F.landed = true; F.phase = 'landed';
      KP.record('Touchdown Halcyon Reach — grade S (92), sink 118 ft/min, 3 m off centre, 58 kt');
      KP.G.result = { delivered: true, note: 'Delivered to Halcyon Reach.', pay: 87, feats: ['greased'] };
      KP.G.screen = 'debrief';
    }
    KP.G.paused = shot !== 'debrief';
  }
  KP.renderScreen();
  if (shot === 'storm') KP.renderDecision();
  return true;
};
