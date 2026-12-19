// Final approach: centreline, sink rate, speed and orientation grade the landing.
KP.stepApproach = (F, dt) => {
  if (F.phase !== 'approach') return;
  F.approach -= dt * (F.speed / 62) / 15;
  if (F.approach <= 0 || F.alt <= 45) KP.touchdown(F);
};
KP.gradeLanding = (F) => {
  const centre = Math.abs(F.x), sink = Math.max(0, -F.altVel * 60);
  let score = 100 - centre * 46 - Math.max(0, sink - 160) / 9
    - Math.max(0, F.speed - 66) * 1.5 - Math.max(0, 46 - F.speed) * 1.2
    - (F.inverted ? 26 : 0) - F.damage * 0.35;
  score = Math.round(KP.clamp(score, 0, 100));
  const grade = score >= 88 ? 'S' : score >= 74 ? 'A' : score >= 58 ? 'B' : score >= 40 ? 'C' : 'D';
  return { score, grade, centreM: Math.round(centre * 22), sink: Math.round(sink) };
};
KP.touchdown = (F) => {
  if (F.landed) return;
  const g = KP.gradeLanding(F); F.grade = g;
  if (g.sink > 900 || F.speed > 96) KP.damage(F, 16, 'heavy arrival');
  else if (g.sink > 550) KP.damage(F, 7, 'firm arrival');
  if (F.inverted) KP.damage(F, 6, 'inverted arrival');
  KP.record('Touchdown ' + F.dest.name + ' — grade ' + g.grade + ' (' + g.score + '), sink ' +
    g.sink + ' ft/min, ' + g.centreM + ' m off centre, ' + Math.round(F.speed) + ' kt');
  KP.audio.thud(g.score >= 58);
  KP.finishLeg(true, 'Delivered to ' + F.dest.name + '.');
};
