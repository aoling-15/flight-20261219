// Cover screen wiring.
KP.renderCover = () => {
  const app = document.getElementById('app');
  app.innerHTML = '<div class="cover-grid">' + KP.sortieList() + KP.coverHero() + KP.refitShop() + '</div>';
  app.querySelectorAll('[data-sortie]').forEach((b) => b.onclick = () => {
    KP.G.selSortie = +b.dataset.sortie; KP.G.selLeg = +b.dataset.leg; KP.audio.click(); KP.renderCover(); });
  app.querySelectorAll('[data-plane]').forEach((b) => b.onclick = () => {
    KP.save.planeId = b.dataset.plane; KP.persist(); KP.audio.click(); KP.renderCover(); });
  app.querySelectorAll('[data-refit]').forEach((b) => b.onclick = () => {
    if (KP.buyRefit(b.dataset.refit)) KP.renderCover(); });
  const range = document.getElementById('fuelRange');
  range.oninput = () => { KP.save.fuelPct = +range.value; KP.persist(); KP.renderCover();
    const r2 = document.getElementById('fuelRange'); r2.focus(); };
  document.getElementById('launchBtn').onclick = () => {
    KP.audio.ensure(); KP.launch(KP.G.selSortie, KP.G.selLeg); };
  document.getElementById('atlasBtn').onclick = () => KP.toggleCodex(true);
};
