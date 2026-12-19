// Arcade flight model: bank to turn, pitch to climb, throttle for speed.
// Inverted flight flips pitch sense and gravity bites harder — that is the hook.
KP.stepPhysics = (F, dt) => {
  const inp = KP.input(), ag = F.plane.agility * F.fx.agility *
    (KP.save.fuelPct < 55 ? 1.1 : KP.save.fuelPct > 85 ? 0.92 : 1);
  F.bank = KP.lerp(F.bank, inp.roll * 0.95, Math.min(1, dt * 4.2 * ag));
  F.x = KP.clamp(F.x + F.bank * dt * 0.52 * ag + F.gust * dt, -1.25, 1.25);
  F.heading = (F.heading + F.bank * dt * 16 + 360) % 360;
  const pitchSense = F.inverted ? -1 : 1;
  const climb = inp.pitch * pitchSense * 460 * ag * (F.speed / F.plane.cruise);
  const gravity = (F.inverted ? 92 : 34) * (1 - F.fx.gyro * 0.14);
  const stallSink = F.speed < 44 ? (44 - F.speed) * 14 : 0;
  F.altVel = KP.lerp(F.altVel, climb - gravity - stallSink, Math.min(1, dt * 3));
  F.alt += F.altVel * dt;
  F.pitchVis = KP.lerp(F.pitchVis, inp.pitch * pitchSense, Math.min(1, dt * 5));
  if (inp.throttleUp) F.throttle = KP.clamp(F.throttle + dt * 0.55, 0, 1);
  if (inp.throttleDown) F.throttle = KP.clamp(F.throttle - dt * 0.55, 0, 1);
  const target = F.fuel > 0
    ? (F.plane.cruise + F.fx.engine) * (0.52 + F.throttle * 0.78)
    : 47;
  F.speed = KP.lerp(F.speed, target, Math.min(1, dt * (F.fuel > 0 ? 0.55 : 0.25)));
  F.gust = KP.lerp(F.gust, 0, Math.min(1, dt * 0.8));
  F.flipAnim = Math.max(0, F.flipAnim - dt * 1.6);
  F.shake = Math.max(0, F.shake - dt * 2.2);
  F.bannerT = Math.max(0, F.bannerT - dt);
  KP.burnFuel(F, dt);
};
