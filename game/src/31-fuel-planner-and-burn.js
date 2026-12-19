// Fuel planner: load less, fly lighter and quicker; load more, survive a divert.
KP.fuelPlan = () => {
  const plane = KP.planes.find(p => p.id === KP.save.planeId) || KP.planes[0];
  const tank = plane.tank + KP.refitEffects().tank;
  const load = tank * KP.save.fuelPct / 100;
  const burnPerMin = (0.55 + 0.62 * 0.9) * KP.refitEffects().burn * 60 / 10;
  return { tank, load, minutes: load / burnPerMin,
    weightNote: KP.save.fuelPct < 55 ? 'light — sharper handling, no divert margin'
      : KP.save.fuelPct > 85 ? 'heavy — sluggish, full divert margin' : 'balanced load' };
};
KP.burnFuel = (F, dt) => {
  if (F.fuel <= 0) return;
  F.fuel = Math.max(0, F.fuel - dt * (0.32 + F.throttle * 0.62) * F.fx.burn);
  if (F.fuel === 0) { KP.record('Tanks dry — gliding'); KP.banner('TANKS DRY — GLIDE HER IN', 3); KP.audio.warn(); }
};
