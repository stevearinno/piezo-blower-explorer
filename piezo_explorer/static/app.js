const ids = ['p', 'q', 'pb', 'q0', 'n', 'eff', 'aux', 'bat', 'usable', 'hours'];
const form = document.getElementById('form');
const initial = ids.map(id => document.getElementById(id).value);
const fmt = (x, d = 2) => (Number.isFinite(x) ? x.toFixed(d) : '—');

function draw(v, valid) {
  const c = document.getElementById('chart');
  const r = c.getBoundingClientRect();
  const scale = window.devicePixelRatio || 1;
  c.width = Math.max(1, r.width * scale);
  c.height = 250 * scale;

  const g = c.getContext('2d');
  g.scale(scale, scale);
  const w = c.width / scale;
  const h = 250;
  if (!valid) return;

  const l = 52, b = 39, t = 14, right = 14;
  const xmax = Math.max(v.n * v.q0, v.q) * 1.12;
  const ymax = Math.max(v.pb, v.p) * 1.12;
  const X = x => l + (x / xmax) * (w - l - right);
  const Y = y => h - b - (y / ymax) * (h - b - t);

  g.font = '11px system-ui';
  g.lineWidth = 1;
  for (let i = 0; i <= 4; i++) {
    const x = (xmax * i) / 4;
    const y = (ymax * i) / 4;
    g.strokeStyle = '#344357';
    g.beginPath();
    g.moveTo(X(x), t);
    g.lineTo(X(x), h - b);
    g.moveTo(l, Y(y));
    g.lineTo(w - right, Y(y));
    g.stroke();

    g.fillStyle = '#aab9ca';
    g.textAlign = 'center';
    g.fillText(x.toFixed(0), X(x), h - b + 15);
    g.textAlign = 'right';
    g.fillText(y.toFixed(1), l - 5, Y(y) + 4);
  }

  g.textAlign = 'center';
  g.fillText('Flow (L/min)', (l + w - right) / 2, h - 4);
  g.save();
  g.translate(11, (t + h - b) / 2);
  g.rotate(-Math.PI / 2);
  g.fillText('Pressure (cmH₂O)', 0, 0);
  g.restore();

  g.strokeStyle = '#62b8ff';
  g.lineWidth = 2.5;
  g.beginPath();
  g.moveTo(X(0), Y(v.pb));
  g.lineTo(X(v.n * v.q0), Y(0));
  g.stroke();

  g.fillStyle = '#f5b858';
  g.beginPath();
  g.arc(X(v.q), Y(v.p), 5, 0, Math.PI * 2);
  g.fill();
}

function update() {
  const v = Object.fromEntries(ids.map(id => [id, Number(document.getElementById(id).value)]));
  const valid = form.checkValidity() && ids.every(id => document.getElementById(id).value !== '' && Number.isFinite(v[id]));
  const cards = document.getElementById('cards');
  const status = document.getElementById('status');

  if (!valid) {
    cards.innerHTML = '';
    status.textContent = 'Enter valid values in every field.';
    draw(v, false);
    return;
  }

  const single = v.q0 * Math.max(0, 1 - v.p / v.pb);
  const available = single * v.n;
  const feasible = available + 1e-9 >= v.q;
  const needed = single > 0 ? Math.ceil(v.q / single) : Infinity;
  const air = (v.p * 98.0665 * v.q) / 60000;
  const power = air / (v.eff / 100) + v.aux;
  const runtime = (v.bat * v.usable) / 100 / power;
  const energy = (power * v.hours) / (v.usable / 100);

  const entries = [
    ['Flow at target pressure', fmt(available, 1) + ' L/min'],
    ['Minimum ideal modules', Number.isFinite(needed) ? String(needed) : 'Impossible'],
    ['Air power at target', fmt(air) + ' W'],
    ['Estimated system power', fmt(power) + ' W'],
    ['Runtime at target', fmt(runtime, 1) + ' h'],
    ['Battery for desired runtime', fmt(energy, 1) + ' Wh'],
  ];

  cards.innerHTML = entries
    .map(([a, b]) => `<div class="card"><div class="caption">${a}</div><div class="value">${b}</div></div>`)
    .join('');

  status.style.color = feasible && runtime >= v.hours ? '#7bd9ce' : '#f5b858';
  status.textContent =
    (!feasible ? 'Flow target not met. ' : 'Flow target met in this model. ') +
    (runtime >= v.hours ? 'Battery estimate meets runtime.' : 'Battery estimate falls short.') +
    (!feasible ? ' Power and runtime shown are hypothetical at the requested flow.' : '');

  draw(v, true);
}

form.addEventListener('input', update);
form.addEventListener('submit', e => e.preventDefault());
document.getElementById('reset').onclick = () => {
  ids.forEach((id, i) => {
    document.getElementById(id).value = initial[i];
  });
  update();
};
window.addEventListener('resize', update);
update();
