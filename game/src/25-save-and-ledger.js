// Persistent campaign: scrip, refits, finished legs, feats. localStorage only.
KP.save = (() => {
  const blank = { scrip: 120, owned: {}, done: {}, feats: {}, planeId: 'kestrel', fuelPct: 80 };
  try { return Object.assign(blank, JSON.parse(localStorage.getItem('kestrel-post') || '{}')); }
  catch { return blank; }
})();
KP.persist = () => { try { localStorage.setItem('kestrel-post', JSON.stringify(KP.save)); } catch {} };
KP.legKey = (s, l) => s + '-' + l;
KP.legUnlocked = (s, l) => (s === 0 && l === 0) ||
  !!KP.save.done[KP.legKey(l > 0 ? s : s - 1, l > 0 ? l - 1 : 2)];
KP.nextLeg = () => {
  for (let s = 0; s < 9; s++) for (let l = 0; l < 3; l++)
    if (!KP.save.done[KP.legKey(s, l)]) return { s, l };
  return { s: 8, l: 2 };
};
