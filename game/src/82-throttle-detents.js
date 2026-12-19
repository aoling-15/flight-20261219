// Throttle detents: cruise and approach notches click as you pass them.
let _lastDetent = -1;
const _phys82 = KP.stepPhysics;
KP.stepPhysics = (F, dt) => { _phys82(F, dt);
  const detent = F.throttle < 0.3 ? 0 : F.throttle < 0.72 ? 1 : 2;
  if (detent !== _lastDetent) { _lastDetent = detent; KP.audio.tone(520 + detent * 90, 0.05, 'triangle', 0.02); }
};
