// One fixed-order step: physics, rings, storm, approach, sea check.
KP.stepFlight = (dt) => {
  const F = KP.G.F;
  if (!F || KP.G.paused || KP.G.decision || F.landed) return;
  F.time += dt;
  KP.stepPhysics(F, dt);
  KP.stepRings(F, dt);
  if (KP.G.decision || F.landed) return;
  KP.stepStorm(F, dt);
  KP.stepApproach(F, dt);
  if (F.phase === 'rings' && F.alt <= 60) {
    KP.finishLeg(false, 'Ditched in the Narrows at ' + Math.round(F.speed) + ' kt.');
  }
  F.alt = KP.clamp(F.alt, 0, 3400);
};
