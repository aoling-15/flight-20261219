// Approach checklist ticks itself off: centre, speed band, sink, orientation.
KP.checklist = (F) => {
  if (F.phase !== 'approach') return '';
  const item = (ok, label) => '<div class="inst-row"><span>' + (ok ? '☑' : '☐') + ' ' + label + '</span></div>';
  return '<h3>APPROACH CHECKLIST</h3>' +
    item(Math.abs(F.x) < 0.22, 'centred on runway') +
    item(F.speed >= 48 && F.speed <= 68, 'speed 48–68 kt') +
    item(F.altVel > -8, 'sink under 480 ft/min') +
    item(!F.inverted, 'world upright') +
    item(F.alt < 900, 'descending through 900 ft');
};
const _inst = KP.instrumentsHtml;
KP.instrumentsHtml = (F) => _inst(F) + KP.checklist(F);
