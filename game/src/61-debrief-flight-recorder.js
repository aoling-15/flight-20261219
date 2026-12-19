// Debrief: grade, pay, feats and the full flight-recorder transcript.
KP.renderDebrief = () => {
  const F = KP.G.F, R = KP.G.result, app = document.getElementById('app');
  const featNames = R.feats.map((id) => KP.feats.find(f => f.id === id).name);
  const next = KP.nextLeg();
  app.innerHTML = '<div class="debrief panel">' +
    '<div class="kicker">FLIGHT RECORDER DEBRIEF</div>' +
    '<div class="grade-row"><div class="grade">' + F.grade.grade + '</div><div>' +
    '<h2>' + KP.esc(R.note) + '</h2>' +
    '<p>Sortie ' + (F.s + 1) + ' leg ' + (F.l + 1) + ' · rings ' + F.hits + '/8 · flips ' + F.flips +
    ' · fuel left ' + Math.round(F.fuel) + ' · hull ' + Math.round(F.hull) + '% · time ' +
    Math.floor(F.time / 60) + ':' + String(Math.floor(F.time % 60)).padStart(2, '0') + '</p>' +
    '<p>Landing score ' + F.grade.score + ' · sink ' + F.grade.sink + ' ft/min · ' +
    F.grade.centreM + ' m off centreline' + (F.inverted ? ' · landed INVERTED' : '') + '</p>' +
    '<p class="pay">+' + R.pay + ' scrip (balance ' + KP.save.scrip + ')' +
    (featNames.length ? ' · feats: ' + KP.esc(featNames.join(', ')) : '') + '</p></div></div>' +
    '<ol class="recorder">' + F.recorder.map((r) => '<li>' + KP.esc(r) + '</li>').join('') + '</ol>' +
    '<div class="decision-row">' +
    '<button id="nextBtn"><b>NEXT LEG</b><span>Sortie ' + (next.s + 1) + ' leg ' + (next.l + 1) + '</span></button>' +
    '<button id="reflyBtn"><b>REFLY THIS LEG</b><span>chase a better grade</span></button>' +
    '<button id="coverBtn"><b>MAIL LINE</b><span>refits, fuel planner, sorties</span></button></div></div>';
  document.getElementById('nextBtn').onclick = () => { KP.G.selSortie = next.s; KP.G.selLeg = next.l; KP.launch(next.s, next.l); };
  document.getElementById('reflyBtn').onclick = () => KP.launch(F.s, F.l);
  document.getElementById('coverBtn').onclick = () => { KP.G.screen = 'cover'; KP.G.F = null; KP.renderScreen(); };
};
