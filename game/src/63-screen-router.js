// Screen router.
KP.renderScreen = () => {
  KP.paintCounts();
  if (KP.G.screen === 'cover') KP.renderCover();
  else if (KP.G.screen === 'flight') KP.renderFlight();
  else if (KP.G.screen === 'debrief') KP.renderDebrief();
  else if (KP.G.screen === 'codex') KP.renderCodex();
};
