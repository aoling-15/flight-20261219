// Passing a ring inverts the world. Missing one keeps you upright —
// sometimes the deliberate skip is the only way to land the right way up.
KP.stepRings = (F, dt) => {
  if (F.phase !== 'rings') return;
  F.ringDist += dt * (F.speed / 62) / 6.4;
  if (F.ringDist < 1) return;
  F.ringDist = 0;
  const ring = F.leg.rings[F.ringIdx];
  const dx = Math.abs(F.x - ring.x), dalt = Math.abs(F.alt - ring.alt);
  if (dx < 0.36 && dalt < 360) {
    ring.hit = true; F.hits++; F.streak++; F.maxStreak = Math.max(F.maxStreak, F.streak);
    F.inverted = !F.inverted; F.flips++; F.flipAnim = 1; F.shake = Math.max(F.shake, 0.35);
    KP.banner(F.inverted ? 'RING ' + (F.ringIdx + 1) + ' — WORLD INVERTED · pitch sense flipped'
                         : 'RING ' + (F.ringIdx + 1) + ' — WORLD RIGHTED', 2.8);
    KP.record('Ring ' + (F.ringIdx + 1) + ' hit — ' + (F.inverted ? 'inverted' : 'righted'));
    KP.audio.ring(F.inverted);
  } else {
    ring.hit = false; F.misses++; F.streak = 0;
    KP.banner('RING ' + (F.ringIdx + 1) + ' MISSED — still ' + (F.inverted ? 'inverted' : 'upright'), 2.2);
    KP.record('Ring ' + (F.ringIdx + 1) + ' missed (off by ' + Math.round(dalt) + ' ft)');
    KP.audio.miss();
  }
  F.ringIdx++;
  if (F.ringIdx === 4 && !F.decisionDone) KP.offerDivert();
  if (F.ringIdx >= F.leg.rings.length) {
    F.phase = 'approach'; F.approach = 1;
    KP.banner('FINAL APPROACH — ' + F.dest.name + ' · descend, centre, slow to 50–65 kt', 3.4);
    KP.record('Final approach ' + F.dest.name + (F.inverted ? ' (INVERTED)' : ''));
  }
};
