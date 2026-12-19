// Atlas: the numbers page — counts, fields, feats, hazards, all from registry.
KP.toggleCodex = (force) => {
  if (KP.G.screen === 'codex' && !force) { KP.G.screen = KP.G.prevScreen || 'cover'; }
  else { KP.G.prevScreen = KP.G.screen === 'codex' ? KP.G.prevScreen : KP.G.screen; KP.G.screen = 'codex'; }
  KP.renderScreen();
};
KP.renderCodex = () => {
  const c = KP.counts, app = document.getElementById('app');
  const big = [[c.sorties,'SORTIES'],[c.legs,'LEGS'],[c.rings,'FLIP RINGS'],[c.fields,'FIELDS'],
    [c.contracts,'CONTRACTS'],[c.refits,'REFITS'],[c.fronts,'STORM FRONTS'],[c.feats,'FEATS']];
  app.innerHTML = '<div class="codex panel"><h2>ATLAS OF THE VESPERINE NARROWS</h2>' +
    '<p class="hook small">Every ring flips the world upside down.</p>' +
    '<div class="big-counts">' + big.map(([n, l]) =>
      '<div><b>' + n + '</b><span>' + l + '</span></div>').join('') + '</div>' +
    '<div class="codex-cols"><div><h3>12 FIELDS</h3>' + KP.fields.map((f) =>
      '<div class="inst-row"><span>' + KP.esc(f.name) + '</span><b>' + f.runwayM + ' m · ' +
      KP.pad3(f.heading) + '°</b></div>').join('') + '</div>' +
    '<div><h3>24 FEATS (' + Object.keys(KP.save.feats).length + ' earned)</h3>' + KP.feats.map((f) =>
      '<div class="inst-row"><span>' + (KP.save.feats[f.id] ? '★ ' : '☆ ') + KP.esc(f.name) +
      '</span><b>' + KP.esc(f.note) + '</b></div>').join('') + '</div>' +
    '<div><h3>8 STORM HAZARDS</h3>' + KP.hazards.map((h) =>
      '<div class="inst-row"><span>' + KP.esc(h.name) + '</span><b>' + KP.esc(h.note) + '</b></div>').join('') +
    '<h3>3 FRONTS</h3>' + KP.fronts.map((f) =>
      '<div class="inst-row"><span>' + KP.esc(f.name) + '</span><b>' + KP.esc(f.note) + '</b></div>').join('') +
    '</div></div><button class="launch" id="codexBack">BACK (Tab)</button></div>';
  document.getElementById('codexBack').onclick = () => KP.toggleCodex();
};
