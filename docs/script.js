(function initializePortfolio() {
  'use strict';
  const root = document.getElementById('ug-portfolio');
  if (!root) return;
  const menuButton = root.querySelector('.ug-menu-toggle');
  const navigation = root.querySelector('.ug-nav-links');
  const sectionLinks = Array.from(navigation.querySelectorAll('a[href^="#"]'));
  function closeMenu() {
    navigation.classList.remove('ug-menu-open');
    menuButton.setAttribute('aria-expanded', 'false');
  }
  menuButton.addEventListener('click', function () {
    const open = menuButton.getAttribute('aria-expanded') !== 'true';
    menuButton.setAttribute('aria-expanded', String(open));
    navigation.classList.toggle('ug-menu-open', open);
  });
  navigation.addEventListener('click', function (event) {
    const link = event.target.closest('a');
    if (!link) return;
    closeMenu();
    if (link.getAttribute('href').startsWith('#')) {
      sectionLinks.forEach(function (item) { item.removeAttribute('aria-current'); });
      link.setAttribute('aria-current', 'location');
    }
  });
  root.addEventListener('keydown', function (event) {
    if (event.key === 'Escape' && menuButton.getAttribute('aria-expanded') === 'true') {
      closeMenu();
      menuButton.focus();
    }
  });
  root.querySelectorAll('[data-citation]').forEach(function (button) {
    const target = root.querySelector('#' + button.getAttribute('data-citation'));
    if (!target) return;
    button.addEventListener('click', function () {
      const open = button.getAttribute('aria-expanded') !== 'true';
      button.setAttribute('aria-expanded', String(open));
      target.hidden = !open;
    });
  });
  if (!root.hasAttribute('data-inline-preview') && 'IntersectionObserver' in window) {
    const observer = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        sectionLinks.forEach(function (link) {
          if (link.getAttribute('href') === '#' + entry.target.id) {
            link.setAttribute('aria-current', 'location');
          } else {
            link.removeAttribute('aria-current');
          }
        });
      });
    }, { rootMargin: '-10% 0px -65% 0px', threshold: 0 });
    root.querySelectorAll('main > section').forEach(function (section) { observer.observe(section); });
  }
})();
