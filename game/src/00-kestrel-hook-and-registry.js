// KESTREL POST — every ring flips the world upside down.
// Fly the dawn mail across the Vesperine Narrows while a storm front
// closes the fields behind you. Original place, job, names and art.
window.KP = {
  title: 'KESTREL POST',
  hook: 'Every ring flips the world upside down — fly the dawn mail through a closing storm.',
  place: 'the Vesperine Narrows',
  fields: [], planes: [], refits: [], hazards: [], feats: [],
  sorties: [], contracts: [], fronts: [], cargoKinds: [],
  counts: null,
  check() {
    const c = this.counts, bad = [];
    const eq = (label, a, b) => { if (a !== b) bad.push(label + ' ' + a + '!=' + b); };
    eq('fields', this.fields.length, 12);
    eq('planes', this.planes.length, 4);
    eq('refits', this.refits.length, 18);
    eq('hazards', this.hazards.length, 8);
    eq('feats', this.feats.length, 24);
    eq('sorties', this.sorties.length, 9);
    eq('contracts', this.contracts.length, 36);
    eq('fronts', this.fronts.length, 3);
    eq('legs', c.legs, 27); eq('rings', c.rings, 216);
    const ids = new Set();
    for (const list of [this.fields, this.planes, this.refits, this.feats, this.sorties, this.contracts])
      for (const x of list) { if (ids.has(x.id)) bad.push('dup ' + x.id); ids.add(x.id); }
    if (bad.length) throw new Error('registry check: ' + bad.join(', '));
    return true;
  },
};
