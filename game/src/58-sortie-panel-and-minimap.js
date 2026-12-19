// Right panel: leg progress, rings, destination, storm closure, minimap strip.
KP.sortiePanelHtml = (F) => {
  const ringDots = F.leg.rings.map((r, i) =>
    '<i class="' + (r.hit === true ? 'hit' : r.hit === false ? 'miss' : i === F.ringIdx ? 'next' : '') + '">' +
    (i + 1) + '</i>').join('');
  const fields = KP.fields.map((f) =>
    '<i class="' + (f.id === F.dest.id ? 'dest' : f.dist < F.leg.from.dist ? 'closed' : '') +
    '" title="' + KP.esc(f.name) + '"></i>').join('');
  return '<h3>SORTIE ' + (F.s + 1) + ' · LEG ' + (F.l + 1) + '/3</h3>' +
    '<div class="inst-row"><span>' + KP.esc(F.leg.sortie.name) + '</span></div>' +
    '<div class="inst-row"><span>CARGO</span><b>' + KP.esc(F.leg.contract.name) + '</b></div>' +
    '<div class="inst-row"><span>DEST</span><b>' + KP.esc(F.dest.name) + (F.diverted ? ' (divert)' : '') + '</b></div>' +
    '<div class="ring-dots">' + ringDots + '</div>' +
    '<div class="inst-row"><span>STORM CLOSURE</span><b>' + Math.round(F.storm * 100) + '%</b></div>' +
    '<div class="bar storm"><i style="width:' + (F.storm * 100) + '%"></i></div>' +
    '<div class="minimap">' + fields + '</div>' +
    '<div class="hint">12 fields west→east · gold = destination · dark = closed behind you</div>' +
    '<div class="inst-row"><span>TIME</span><b>' + Math.floor(F.time / 60) + ':' +
    String(Math.floor(F.time % 60)).padStart(2, '0') + '</b></div>';
};
