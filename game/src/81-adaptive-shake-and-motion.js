// Respect reduced-motion: shake and flip drama calm down.
if (window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches) {
  const _dmg = KP.damage;
  KP.damage = (F, amount, why) => { _dmg(F, amount, why); F.shake = Math.min(F.shake, 0.12); };
}
