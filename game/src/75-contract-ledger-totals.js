// Ledger totals: campaign progress in one line for cover and debrief.
KP.ledgerLine = () => {
  const done = Object.keys(KP.save.done).length;
  const grades = Object.values(KP.save.done).join(' ');
  return 'Campaign: ' + done + '/27 legs delivered · grades ' + (grades || '—') +
    ' · feats ' + Object.keys(KP.save.feats).length + '/24 · scrip ' + KP.save.scrip;
};
const _cover75 = KP.renderCover;
KP.renderCover = () => { _cover75();
  const hero = document.querySelector('.hero');
  if (hero) hero.insertAdjacentHTML('beforeend',
    '<div class="keys ledger">' + KP.esc(KP.ledgerLine()) + '</div>');
};
