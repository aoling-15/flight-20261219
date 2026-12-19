// Approach notes per field, shown in the atlas.
KP.fieldNotes = {
  tallowick: 'harbour lights on your left, wax sheds below',
  brinemere: 'salt glare at dawn — trust the heading',
  gullspire: 'cliff rotor on short final, keep speed on',
  osprey: 'sand strip, fleet masts at the threshold',
  vesper: 'town chimneys, fuel depot to starboard',
  halcyon: 'orchard rows, calmest air in the Narrows',
  cinder: 'ash haze, observatory dome marks the field',
  marrow: 'bay crosswind off the whale-oil works',
  saffron: 'spice barges, shoal water both sides',
  tarnhelm: 'thin air — everything happens faster',
  widow: 'rock strip under the last lamp',
  northgate: 'end of the line, turn for home tomorrow',
};
const _codex73 = KP.renderCodex;
KP.renderCodex = () => { _codex73();
  const cols = document.querySelector('.codex-cols');
  if (cols) cols.insertAdjacentHTML('beforeend',
    '<div><h3>APPROACH NOTES</h3>' + KP.fields.map((f) =>
      '<div class="inst-row"><span>' + KP.esc(f.name) + '</span><b>' +
      KP.esc(KP.fieldNotes[f.id]) + '</b></div>').join('') + '</div>');
};
