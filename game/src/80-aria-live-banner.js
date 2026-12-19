// Banner text mirrored to an aria-live region for screen readers.
const _sync80 = KP.syncHud;
KP.syncHud = () => { _sync80();
  const live = document.getElementById('ariaLive'), F = KP.G.F;
  if (live && F && F.bannerT > 0 && live.textContent !== F.banner) live.textContent = F.banner;
};
