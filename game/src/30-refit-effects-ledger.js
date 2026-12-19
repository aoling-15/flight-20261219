// Owned refits fold into real flight numbers.
KP.refitTier = (system) => [3, 2, 1].find(t => KP.save.owned[system + '-' + t]) || 0;
KP.refitEffects = () => ({
  engine: KP.refitTier('engine') * 6,
  tank: KP.refitTier('tanks') * 18,
  burn: 1 - KP.refitTier('tanks') * 0.09,
  agility: 1 + KP.refitTier('wings') * 0.16,
  armour: 1 - KP.refitTier('hull') * 0.2,
  stormkit: KP.refitTier('stormkit'),
  gyro: KP.refitTier('gyro'),
});
KP.buyRefit = (id) => {
  const r = KP.refits.find(x => x.id === id);
  if (!r || KP.save.owned[id] || KP.save.scrip < r.cost) return false;
  if (r.tier > 1 && !KP.save.owned[r.system + '-' + (r.tier - 1)]) return false;
  KP.save.scrip -= r.cost; KP.save.owned[id] = true; KP.persist();
  KP.audio.click(); return true;
};
