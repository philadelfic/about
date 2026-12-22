// Живой фон: тихий граф за текстом.
// - Узлы дрейфуют по x/y и «дышат» по z: медленно растут и уменьшаются, уносясь
//   вглубь и возвращаясь — так сеть живёт в объёме, а не на плоскости.
// - По рёбрам бегут импульсы — «мысли»: яркое ядро с хвостом, а пройденная
//   часть ребра подсвечивается — обмен между узлами виден по всей линии.
// - Достигнув узла, импульс чаще всего продолжает путь дальше по сети:
//   сигнал распространяется, а не гаснет.
// - Граф вокруг курсора размывается ПЛАВНО: чем ближе к курсору, тем сильнее
//   размытие (восемь ступеней, без резкой границы).
// Всегда бордовое на бумаге, очень низкая непрозрачность.
// Без JS и при prefers-reduced-motion — статичный одиночный кадр (без мышиных
// эффектов и без дальнейшей анимации).
(function () {
  var canvas = document.querySelector('.bg-graph');
  if (!canvas || !canvas.getContext) return;

  var ctx = canvas.getContext('2d');
  var reduced = false;
  try {
    reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  } catch (e) {}

  var DPR = 1, W = 0, H = 0, nodes = [], pulses = [], frame = 0;
  var LINK = 150;      // дистанция, на которой рисуем ребро
  var MAX_PULSES = 7;  // сколько импульсов бегает одновременно
  var CHAIN = 0.65;    // вероятность, что импульс продолжит путь дальше по сети

  // мышь: зона плавного размытия вокруг курсора
  var mouse = { x: 0, y: 0, active: false };
  var BLUR_RADIUS = 260; // px — на этом расстоянии размытие полностью стихает

  // ступени размытия: порог близости к курсору (0..1) → css-фильтр.
  // Ступеней много и они близкие по силе — граница растекается плавно,
  // без ступенчатого «лесеночного» эффекта.
  var BANDS = [
    { min: 0.00, filter: 'none' },
    { min: 0.12, filter: 'blur(0.7px)' },
    { min: 0.26, filter: 'blur(1.3px)' },
    { min: 0.40, filter: 'blur(2.0px)' },
    { min: 0.54, filter: 'blur(2.8px)' },
    { min: 0.68, filter: 'blur(3.7px)' },
    { min: 0.82, filter: 'blur(4.6px)' },
    { min: 0.93, filter: 'blur(5.5px)' }
  ];

  window.addEventListener('mousemove', function (e) {
    mouse.x = e.clientX;
    mouse.y = e.clientY;
    mouse.active = true;
  }, { passive: true });
  document.addEventListener('mouseleave', function () {
    mouse.active = false;
  });

  // расстояние от точки до отрезка — «насколько близко ребро к курсору»
  function segDist(px, py, x1, y1, x2, y2) {
    var dx = x2 - x1, dy = y2 - y1;
    var len2 = dx * dx + dy * dy;
    var t = len2 ? ((px - x1) * dx + (py - y1) * dy) / len2 : 0;
    if (t < 0) t = 0;
    if (t > 1) t = 1;
    var cx = x1 + t * dx, cy = y1 + t * dy;
    dx = px - cx; dy = py - cy;
    return Math.sqrt(dx * dx + dy * dy);
  }

  // близость курсора к точке: 1 — курсор на точке, 0 — дальше BLUR_RADIUS
  function proximity(px, py) {
    if (!mouse.active) return 0;
    var dx = mouse.x - px, dy = mouse.y - py;
    var d = Math.sqrt(dx * dx + dy * dy);
    if (d >= BLUR_RADIUS) return 0;
    return 1 - d / BLUR_RADIUS;
  }

  function bandOf(prox) {
    var b = 0;
    for (var i = 1; i < BANDS.length; i++) {
      if (prox >= BANDS[i].min) b = i;
    }
    return b;
  }

  // акцент из CSS-переменной: в светлой теме бордо, в тёмной — светлее
  function accent() {
    var v = '';
    try {
      v = getComputedStyle(document.documentElement).getPropertyValue('--accent').trim();
    } catch (e) {}
    var hex = v.match(/^#([0-9a-f]{6})$/i);
    if (hex) {
      var n = parseInt(hex[1], 16);
      return [(n >> 16) & 255, (n >> 8) & 255, n & 255];
    }
    var rgb = v.match(/\d+/g);
    return rgb ? rgb.slice(0, 3).map(Number) : [125, 46, 53];
  }

  function rgba(c, a) {
    return 'rgba(' + c[0] + ',' + c[1] + ',' + c[2] + ',' + a + ')';
  }

  function resize() {
    DPR = Math.min(window.devicePixelRatio || 1, 2);
    W = window.innerWidth;
    H = window.innerHeight;
    canvas.width = Math.round(W * DPR);
    canvas.height = Math.round(H * DPR);
    canvas.style.width = W + 'px';
    canvas.style.height = H + 'px';
    ctx.setTransform(DPR, 0, 0, DPR, 0, 0);
    seed();
  }

  function seed() {
    var count = Math.max(26, Math.min(64, Math.round((W * H) / 26000)));
    nodes = [];
    for (var i = 0; i < count; i++) {
      nodes.push({
        x: Math.random() * W,
        y: Math.random() * H,
        vx: (Math.random() - 0.5) * 0.3,
        vy: (Math.random() - 0.5) * 0.3,
        r: 1.2 + Math.random() * 1.3,
        hub: i < 3,        // пара крупных узлов — «центры», откуда чаще бегут импульсы
        zphase: Math.random() * 6.2832,  // фаза «дыхания» по оси z
        zspeed: 0.006 + Math.random() * 0.010, // скорость дрейфа по z
        z: 1
      });
    }
    pulses = [];
    frame = 0;
  }

  function neighborsOf(i, maxDist) {
    var res = [], a = nodes[i];
    for (var j = 0; j < nodes.length; j++) {
      if (j === i) continue;
      var b = nodes[j], dx = a.x - b.x, dy = a.y - b.y;
      if (dx * dx + dy * dy < maxDist * maxDist) res.push(j);
    }
    return res;
  }

  // импульс из конкретного узла к случайному соседу
  function spawnFrom(from) {
    var ns = neighborsOf(from, LINK * 1.5);
    if (!ns.length) return;
    pulses.push({
      from: from,
      to: ns[Math.floor(Math.random() * ns.length)],
      t: 0,
      speed: 0.014 + Math.random() * 0.012
    });
  }

  function spawnPulse() {
    // импульсы чаще стартуют от «центров» — так сеть выглядит думающей, а не шумящей
    if (Math.random() < 0.45) {
      spawnFrom(Math.floor(Math.random() * 3)); // один из хабов
    } else {
      spawnFrom(Math.floor(Math.random() * nodes.length));
    }
  }

  function step() {
    var i, n;
    for (i = 0; i < nodes.length; i++) {
      n = nodes[i];
      n.x += n.vx;
      n.y += n.vy;
      if (n.x < -20) n.x = W + 20;
      if (n.x > W + 20) n.x = -20;
      if (n.y < -20) n.y = H + 20;
      if (n.y > H + 20) n.y = -20;
      // дыхание по z: узел уходит вглубь (мельчает, бледнеет) и возвращается
      n.z = 1 + 0.42 * Math.sin(frame * n.zspeed + n.zphase);
    }
    if (frame % 45 === 0 && pulses.length < MAX_PULSES) spawnPulse();
    // продвигаем импульсы; дошедший чаще всего продолжает путь дальше по сети —
    // сигнал распространяется
    for (i = pulses.length - 1; i >= 0; i--) {
      var p = pulses[i];
      p.t += p.speed;
      if (p.t >= 1) {
        pulses.splice(i, 1);
        if (Math.random() < CHAIN) spawnFrom(p.to);
      }
    }
    frame++;
  }

  function draw() {
    var c = accent();
    var i, j, k, a, b, d, prox, band;

    ctx.clearRect(0, 0, W, H);

    // рисуем ступени размытия от слабого к сильному; filter меняется раз на проход
    for (band = 0; band < BANDS.length; band++) {
      ctx.filter = BANDS[band].filter;

      // рёбра
      for (i = 0; i < nodes.length; i++) {
        a = nodes[i];
        for (j = i + 1; j < nodes.length; j++) {
          b = nodes[j];
          d = Math.sqrt((a.x - b.x) * (a.x - b.x) + (a.y - b.y) * (a.y - b.y));
          if (d >= LINK) continue;
          var zavg = (a.z + b.z) / 2;
          prox = 1 - segDist(mouse.x, mouse.y, a.x, a.y, b.x, b.y) / BLUR_RADIUS;
          if (prox < 0) prox = 0;
          if (bandOf(prox) !== band) continue;

          // есть ли импульс на этом ребре (в любую сторону)
          var litA = null, litB = null; // доля пройденного пути от a / от b
          for (k = 0; k < pulses.length; k++) {
            var pl = pulses[k];
            if (pl.from === i && pl.to === j) litA = pl.t;
            if (pl.from === j && pl.to === i) litB = pl.t;
          }

          ctx.lineWidth = 0.6 + 0.5 * zavg;
          ctx.strokeStyle = rgba(c, (0.10 * (1 - d / LINK) * (0.55 + 0.45 * zavg)).toFixed(3));
          ctx.beginPath();
          ctx.moveTo(a.x, a.y);
          ctx.lineTo(b.x, b.y);
          ctx.stroke();

          // пройденная импульсом часть ребра подсвечивается — свечение + ядро.
          // Так «обмен» виден по всей линии, а не только точкой.
          if (litA !== null || litB !== null) {
            var fx = litA !== null ? a.x : b.x;
            var fy = litA !== null ? a.y : b.y;
            var tx = litA !== null ? b.x : a.x;
            var ty = litA !== null ? b.y : a.y;
            var t = litA !== null ? litA : litB;
            var px = fx + (tx - fx) * t;
            var py = fy + (ty - fy) * t;
            ctx.lineWidth = 3.4 * zavg;
            ctx.strokeStyle = rgba(c, (0.023 * zavg).toFixed(3));
            ctx.beginPath();
            ctx.moveTo(fx, fy);
            ctx.lineTo(px, py);
            ctx.stroke();
            ctx.lineWidth = 1.1;
            ctx.strokeStyle = rgba(c, (0.084 * zavg).toFixed(3));
            ctx.beginPath();
            ctx.moveTo(fx, fy);
            ctx.lineTo(px, py);
            ctx.stroke();
          }
        }
      }

      // узлы
      for (i = 0; i < nodes.length; i++) {
        a = nodes[i];
        if (bandOf(proximity(a.x, a.y)) !== band) continue;
        ctx.fillStyle = rgba(c, (a.hub ? 0.5 : 0.3) * Math.min(1.15, Math.max(0.45, a.z)));
        ctx.beginPath();
        ctx.arc(a.x, a.y, Math.max(0.5, a.r * a.z) + (a.hub ? 1.2 : 0), 0, 6.2832);
        ctx.fill();
      }

      // импульсы: яркое ядро + мягкий ореол + хвост из трёх следов
      for (i = pulses.length - 1; i >= 0; i--) {
        var p = pulses[i];
        a = nodes[p.from];
        b = nodes[p.to];
        var z = Math.min(1.2, Math.max(0.6, (a.z + b.z) / 2));
        for (var tail = 3; tail >= 0; tail--) {
          var tt = p.t - tail * 0.022;
          if (tt <= 0) continue;
          var xx = a.x + (b.x - a.x) * tt;
          var yy = a.y + (b.y - a.y) * tt;
          if (bandOf(proximity(xx, yy)) !== band) continue;
          if (tail === 0) {
            ctx.fillStyle = rgba(c, (0.03 * z).toFixed(3));
            ctx.beginPath();
            ctx.arc(xx, yy, 5.5 * z, 0, 6.2832);
            ctx.fill();
            ctx.fillStyle = rgba(c, Math.min(1, (0.18 * z).toFixed(3)));
            ctx.beginPath();
            ctx.arc(xx, yy, Math.max(1, 2.6 * z), 0, 6.2832);
            ctx.fill();
          } else {
            ctx.fillStyle = rgba(c, (0.08 * z / tail).toFixed(3));
            ctx.beginPath();
            ctx.arc(xx, yy, Math.max(0.6, (1.8 * z) / tail), 0, 6.2832);
            ctx.fill();
          }
        }
      }
    }
    ctx.filter = 'none';
  }

  function loop() {
    if (!document.hidden) {
      step();
      draw();
    }
    window.requestAnimationFrame(loop);
  }

  var resizeTimer = null;
  window.addEventListener('resize', function () {
    if (resizeTimer) window.clearTimeout(resizeTimer);
    resizeTimer = window.setTimeout(resize, 150);
  });

  resize();

  if (reduced) {
    // один живой кадр: сеть с разным z и пара импульсов замерших на рёбрах
    for (var k = 0; k < 240; k++) step();
    draw();
  } else {
    loop();
  }
})();
