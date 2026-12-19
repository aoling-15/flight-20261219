// One-line briefing per sortie, shown on the cover contract card.
KP.briefings = [
  'First light, first front far west. Learn the flip where it is gentle.',
  'Serum for the Gullspire clinic. The cliff rotor is awake.',
  'Lamp oil for the lighthouse relief. Land before the lamp does.',
  'Market day: every sack full, every chimney smoking.',
  'Serum into the orchard valley while the second front builds.',
  'Observatory post through ash haze. Watch the downdrafts.',
  'Winter stores for Marrow Bay. The Long Front is coming.',
  'Sanatorium climb: thin air, thick cloud, no shortcuts.',
  'Last lamp to Northgate. Bring the mail home through the dark.',
];
const _cover74 = KP.renderCover;
KP.renderCover = () => { _cover74();
  const card = document.querySelector('.contract-card');
  if (card) card.insertAdjacentHTML('beforeend',
    '<span class="briefing">“' + KP.esc(KP.briefings[KP.G.selSortie]) + '”</span>');
};
