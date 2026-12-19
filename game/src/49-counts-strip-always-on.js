// Counts strip top and bottom on every screen, measured from the registry.
KP.paintCounts = () => {
  const text = KP.countsStrip();
  for (const id of ['countsTop', 'countsBottom']) {
    const n = document.getElementById(id); if (n) n.textContent = text;
  }
};
