// Divert-or-push decision card, flight paused behind it.
KP.renderDecision = () => {
  const F = KP.G.F, slot = document.getElementById('decisionSlot');
  if (!slot) { KP.renderScreen(); return; }
  slot.innerHTML = '<div class="decision panel"><h2>⚠ ' +
    KP.esc(KP.fronts[F.leg.sortie.front].name.toUpperCase()) + ' CLOSING ' +
    KP.esc(F.dest.name.toUpperCase()) + '</h2>' +
    '<p>The front will shut ' + KP.esc(F.dest.name) + ' within the hour. ' +
    KP.esc(F.leg.altField.name) + ' is still open to the east.</p>' +
    '<div class="decision-row">' +
    '<button id="divertBtn"><b>1 · DIVERT</b><span>' + KP.esc(F.leg.altField.name) +
    ' · pay −32% · storm falls behind · hull safe</span></button>' +
    '<button id="pushBtn" class="push"><b>2 · PUSH ON</b><span>' + KP.esc(F.dest.name) +
    ' · pay +45% · front closes 1.7× faster · battering past 72%</span></button>' +
    '</div><div class="hint">Fuel ' + Math.round(F.fuel) + ' · hull ' + Math.round(F.hull) +
    '% · rings ' + F.hits + ' hit / ' + F.misses + ' missed</div></div>';
  document.getElementById('divertBtn').onclick = KP.chooseDivert;
  document.getElementById('pushBtn').onclick = KP.choosePush;
};
