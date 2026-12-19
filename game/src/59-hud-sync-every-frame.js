// Sync HUD text each frame from flight state.
KP.syncHud = () => {
  const F = KP.G.F; if (!F || KP.G.screen !== 'flight') return;
  const top = document.getElementById('hudTop'); if (!top) return;
  top.innerHTML =
    '<div class="gauge"><span>ALTITUDE</span><b>' + KP.fmt(F.alt) + ' ft</b></div>' +
    '<div class="gauge"><span>SPEED</span><b>' + Math.round(F.speed) + ' kt</b></div>' +
    '<div class="gauge"><span>HEADING</span><b>' + KP.pad3(F.heading) + '°</b></div>' +
    '<div class="gauge"><span>FUEL</span><b class="' + (F.fuel < 14 ? 'low' : '') + '">' +
      Math.round(F.fuel) + '/' + F.fuelMax + '</b></div>' +
    '<div class="gauge"><span>HULL</span><b class="' + (F.hull < 40 ? 'low' : '') + '">' +
      Math.round(F.hull) + '%</b></div>' +
    '<div class="gauge"><span>' + (F.phase === 'approach' ? 'RUNWAY' : 'NEXT RING') + '</span><b>' +
      (F.phase === 'approach' ? Math.max(0, Math.round(F.approach * 2400)) + ' m'
        : (F.ringIdx + 1) + '/8 · ' + Math.round((1 - F.ringDist) * 900) + ' m') + '</b></div>' +
    (KP.G.paused && !KP.G.shotMode ? '<div class="gauge paused"><span>PAUSED</span><b>P to resume</b></div>' : '');
  document.getElementById('hudLeft').innerHTML = KP.instrumentsHtml(F);
  document.getElementById('hudRight').innerHTML = KP.sortiePanelHtml(F);
  const banner = document.getElementById('banner');
  banner.textContent = F.bannerT > 0 ? F.banner : '';
  banner.className = 'banner' + (F.bannerT > 0 ? ' show' : '');
  document.getElementById('ticker').textContent =
    'RECORDER · ' + (F.recorder[F.recorder.length - 1] || '');
};
