// The front closes fields on a clock; hazards are telegraphed, then bite.
KP.stepStorm = (F, dt) => {
  const front = KP.fronts[F.leg.sortie.front];
  F.storm = KP.clamp(F.storm + dt * 0.0062 * front.power * (F.pushed ? 1.7 : 1), 0, 1);
  if (F.pushed && F.storm > 0.72) KP.damage(F, dt * 1.5, 'storm battering');
  F.hazardT -= dt;
  if (F.hazardWarn > 0) {
    F.hazardWarn -= dt;
    if (F.hazardWarn <= 0 && F.hazard) KP.applyHazard(F, F.hazard);
  } else if (F.hazardT <= 0 && F.phase === 'rings') {
    const rng = Math.random;
    F.hazard = KP.hazards[Math.floor(rng() * KP.hazards.length)];
    F.hazardWarn = 1.4 + F.fx.gyro * 0.5;
    F.hazardT = (15 - front.power * 7) * (0.7 + rng() * 0.7);
    KP.banner('⚠ ' + F.hazard.name.toUpperCase() + ' AHEAD — ' + F.hazard.note, 2.4);
    KP.audio.warn();
  }
};
KP.damage = (F, amount, why) => {
  const dealt = amount * F.fx.armour;
  F.hull = Math.max(0, F.hull - dealt); F.damage += dealt;
  if (amount >= 2) KP.record('Hull -' + Math.round(dealt) + ' (' + why + ') → ' + Math.round(F.hull));
  if (F.hull <= 0 && !F.landed) KP.finishLeg(false, 'Hull gave out — ditched in the Narrows.');
};
KP.applyHazard = (F, h) => {
  const blunt = 1 - F.fx.stormkit * 0.26, p = h.power * blunt;
  F.shake = Math.max(F.shake, 0.7);
  if (h.id === 'icing') { F.speed -= 9 * blunt; F.altVel -= 160 * blunt; }
  if (h.id === 'lightning') KP.damage(F, 7 * blunt, 'lightning');
  if (h.id === 'shear' || h.id === 'downdraft') F.altVel -= 420 * p * 3;
  if (h.id === 'hail') KP.damage(F, 5 * blunt, 'hail');
  if (h.id === 'crosswind') F.gust = (Math.random() < 0.5 ? -1 : 1) * 0.55 * blunt;
  if (h.id === 'fog') KP.banner('FOG — trust the instruments: ALT / SPD / HDG', 2.6);
  if (h.id === 'turbulence') { F.gust = (Math.random() - 0.5) * 0.7; F.altVel += (Math.random() - 0.5) * 260; }
  KP.record(h.name + ' struck' + (F.fx.stormkit ? ' (storm kit blunted it)' : ''));
  F.hazard = null;
};
