// Cover: hook first, job and place named, launch where the eye lands.
KP.coverHero = () => {
  const next = KP.nextLeg(), sortie = KP.sorties[KP.G.selSortie];
  const leg = KP.buildLeg(KP.G.selSortie, KP.G.selLeg);
  const plan = KP.fuelPlan();
  return '<section class="panel hero">' +
    '<div class="kicker">THE VESPERINE NARROWS · DAWN MAIL LINE</div>' +
    '<h1>KESTREL POST</h1>' +
    '<p class="hook">Every ring flips the world upside down.</p>' +
    '<p class="sub">Fly letters, clinic serum and lamp oil across 12 island fields ' +
    'while three storm fronts close the strips behind you. Hit a ring and sky and sea ' +
    'swap — pitch sense flips with them. Miss one on purpose if you mean to land upright.</p>' +
    '<div class="contract-card"><b>' + KP.esc(leg.contract.name) + '</b>' +
    '<span>Sortie ' + (KP.G.selSortie + 1) + ' · ' + KP.esc(sortie.name) + ' · Leg ' + (KP.G.selLeg + 1) + '/3 · ' +
    KP.esc(leg.from.name) + ' → ' + KP.esc(leg.to.name) + ' · pays ~' +
    Math.round(leg.contract.pay / 3) + ' scrip + rings + grade</span>' +
    '<span class="warnline">' + KP.esc(KP.fronts[sortie.front].name) + ': ' +
    KP.esc(KP.fronts[sortie.front].note) + '</span></div>' +
    KP.planeSelect() + KP.fuelPanel(plan) +
    '<button class="launch" id="launchBtn">✈ LAUNCH LEG ' + (KP.G.selLeg + 1) + ' — 8 FLIP RINGS</button>' +
    '<div class="keys">←→ / A D bank · ↑↓ / W S pitch (flips when inverted) · R/F throttle · ' +
    'drag mouse to steer · C cockpit · P pause · Tab atlas · M mute</div>' +
    '<div class="keys">Next unfinished: Sortie ' + (next.s + 1) + ' leg ' + (next.l + 1) +
    ' · scrip <b>' + KP.save.scrip + '</b> · feats ' + Object.keys(KP.save.feats).length + '/24</div>' +
    '</section>';
};
