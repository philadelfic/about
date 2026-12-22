// Переключение темы. Ключ своего прототипа — при переносе в портал
// заменить на 'about.theme', чтобы выбор темы сохранился у посетителей.
(function () {
  var root = document.documentElement;
  var KEY = 'about-alt.theme';

  function current() {
    if (root.dataset.theme) return root.dataset.theme;
    return window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
  }

  function paint() {
    var theme = current();
    document.querySelectorAll('[data-theme-toggle]').forEach(function (btn) {
      btn.textContent = theme === 'dark' ? 'светлая тема' : 'тёмная тема';
    });
  }

  document.querySelectorAll('[data-theme-toggle]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var next = current() === 'dark' ? 'light' : 'dark';
      root.dataset.theme = next;
      try { localStorage.setItem(KEY, next); } catch (e) {}
      paint();
    });
  });

  paint();
})();
