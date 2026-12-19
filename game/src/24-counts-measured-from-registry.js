// Counts are measured from the registries, never hand-written into the strip.
KP.counts = {
  sorties: KP.sorties.length,
  legs: KP.sorties.reduce((a, s) => a + s.legs, 0),
  rings: KP.sorties.reduce((a, s) => a + s.legs * s.ringsPerLeg, 0),
  fields: KP.fields.length,
  contracts: KP.contracts.length,
  refits: KP.refits.length,
  fronts: KP.fronts.length,
  feats: KP.feats.length,
  planes: KP.planes.length,
  hazards: KP.hazards.length,
};
KP.countsStrip = () => {
  const c = KP.counts;
  return c.sorties + ' SORTIES · ' + c.legs + ' LEGS · ' + c.rings + ' FLIP RINGS · ' +
    c.fields + ' FIELDS · ' + c.contracts + ' CONTRACTS · ' + c.refits + ' REFITS · ' +
    c.fronts + ' STORM FRONTS · ' + c.feats + ' FEATS · ' + c.planes + ' MAILPLANES';
};
KP.check();
