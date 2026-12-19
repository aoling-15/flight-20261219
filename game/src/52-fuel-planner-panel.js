// Fuel planner slider with endurance and weight trade-off spelled out.
KP.fuelPanel = (plan) => '<div class="fuel-panel"><label>FUEL PLANNER — ' +
  KP.save.fuelPct + '% · ' + Math.round(plan.load) + '/' + plan.tank +
  ' · ~' + plan.minutes.toFixed(1) + ' min endurance</label>' +
  '<input id="fuelRange" type="range" min="35" max="100" value="' + KP.save.fuelPct + '">' +
  '<span>' + KP.esc(plan.weightNote) + '</span></div>';
