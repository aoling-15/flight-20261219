// Lit instruments: attitude ball, compass, vertical speed, throttle.
KP.instrumentsHtml = (F) => {
  const att = 'transform:rotate(' + (-F.bank * 52) + 'deg) translateY(' + (F.pitchVis * 16) + 'px)';
  return '<h3>INSTRUMENTS</h3>' +
    '<div class="attitude"><div class="att-ball" style="' + att + '">' +
    '<div class="att-sky"></div><div class="att-sea"></div></div><div class="att-plane">✈</div></div>' +
    '<div class="inst-row"><span>HDG</span><b>' + KP.pad3(F.heading) + '°</b></div>' +
    '<div class="inst-row"><span>V/S</span><b>' + (F.altVel >= 0 ? '+' : '') + Math.round(F.altVel * 60) + ' ft/m</b></div>' +
    '<div class="inst-row"><span>THR</span><b>' + Math.round(F.throttle * 100) + '%</b></div>' +
    '<div class="bar"><i style="width:' + (F.throttle * 100) + '%"></i></div>' +
    '<div class="inst-row"><span>WORLD</span><b class="' + (F.inverted ? 'inv' : '') + '">' +
    (F.inverted ? 'INVERTED ▼' : 'UPRIGHT ▲') + '</b></div>' +
    '<div class="hint">' + (F.inverted ? 'pitch sense flipped — ↑ now dives' : 'next ring flips the world') + '</div>';
};
