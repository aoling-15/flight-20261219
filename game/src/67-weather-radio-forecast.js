// Weather radio: next hazard window and closure ETA, appended to sortie panel.
KP.forecast = (F) => {
  const front = KP.fronts[F.leg.sortie.front];
  const eta = Math.max(0, Math.round((1 - F.storm) / (0.0062 * front.power * (F.pushed ? 1.7 : 1))));
  return '<div class="inst-row"><span>RADIO</span><b>' + KP.esc(front.name) + ' · field shuts ~' +
    eta + 's</b></div><div class="hint">hazard window ' +
    (F.hazardWarn > 0 ? 'NOW — ' + F.hazard.name : 'in ~' + Math.max(0, Math.round(F.hazardT)) + 's') + '</div>';
};
const _sortiePanel = KP.sortiePanelHtml;
KP.sortiePanelHtml = (F) => _sortiePanel(F) + KP.forecast(F);
