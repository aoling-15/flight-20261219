// A leg: 8 flip rings on a seeded line from one field toward the next.
// Ring altitude/lateral offsets are the steering puzzle; skipping is legal.
KP.buildLeg = (s, l) => {
  const sortie = KP.sorties[s], rng = KP.rng(1900 + s * 131 + l * 17);
  const rings = [];
  let x = 0, alt = 1400;
  for (let i = 0; i < sortie.ringsPerLeg; i++) {
    x = KP.clamp(x + (rng() - 0.5) * 1.15, -0.78, 0.78);
    alt = KP.clamp(alt + (rng() - 0.5) * 1150, 650, 2600);
    rings.push({ x: +x.toFixed(2), alt: Math.round(alt), hit: null });
  }
  const from = KP.fields.find(f => f.id === sortie.from);
  const to = KP.fields.find(f => f.id === sortie.to);
  const altField = KP.fields[Math.min(11, KP.fields.indexOf(to) + 1)] || from;
  const contract = KP.contracts.find(c => c.field === sortie.to && c.cargo === sortie.cargo);
  return { sortie, from, to, altField, contract, rings };
};
