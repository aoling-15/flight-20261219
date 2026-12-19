// What the grade was made of, spelled out at debrief.
const _debrief76 = KP.renderDebrief;
KP.renderDebrief = () => { _debrief76();
  const F = KP.G.F, box = document.querySelector('.debrief .grade-row');
  if (box) box.insertAdjacentHTML('afterend',
    '<p class="hint">Grade = centreline, sink, speed band, orientation and hull. ' +
    'S needs 88+: centred, gentle, 48–68 kt, upright. ' +
    (F.inverted ? 'Landing inverted cost 26 points and 6 hull — skip a ring next time to stay upright.'
      : 'You landed upright.') + '</p>');
};
