// Mid-leg the destination starts closing. Divert safe for less pay,
// or push through the front for a bonus and a battering.
KP.offerDivert = () => {
  const F = KP.G.F; F.decisionDone = true; KP.G.decision = true;
  KP.record(KP.fronts[F.leg.sortie.front].name + ' closing ' + F.dest.name + ' — divert or push?');
  KP.audio.warn(); KP.renderDecision();
};
KP.chooseDivert = () => {
  const F = KP.G.F; KP.G.decision = false; F.diverted = true;
  F.dest = F.leg.altField; F.storm = Math.max(0.1, F.storm - 0.22);
  KP.record('DIVERTED to ' + F.dest.name + ' — pay cut, hull safe');
  KP.banner('DIVERTING — ' + F.dest.name + ' · storm falling behind', 3);
  KP.audio.click(); KP.renderScreen();
};
KP.choosePush = () => {
  const F = KP.G.F; KP.G.decision = false; F.pushed = true;
  KP.record('PUSHING ON into ' + F.dest.name + ' — bonus if you make it');
  KP.banner('PUSHING ON — front closing fast, bonus on delivery', 3);
  KP.audio.click(); KP.renderScreen();
};
