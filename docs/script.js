'use strict';
const menuButton = document.querySelector('.menu-toggle');
const navigation = document.querySelector('.nav-links');
const navigationLinks = [...document.querySelectorAll('.nav-links a[href^="#"]')];
function closeMenu() {
  navigation.classList.remove('open');
  menuButton.setAttribute('aria-expanded', 'false');
}
menuButton.addEventListener('click', () => {
  const expanded = menuButton.getAttribute('aria-expanded') === 'true';
  navigation.classList.toggle('open', !expanded);
  menuButton.setAttribute('aria-expanded', String(!expanded));
});
navigation.querySelectorAll('a').forEach(link => link.addEventListener('click', closeMenu));
document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && navigation.classList.contains('open')) {
    closeMenu(); menuButton.focus();
  }
});
document.addEventListener('click', event => {
  if (!event.target.closest('.topbar')) closeMenu();
});
window.matchMedia('(min-width: 831px)').addEventListener('change', closeMenu);
const sections = [...document.querySelectorAll('.page-section')];
let framePending = false;
function updateActiveSection() {
  let active = sections[0];
  for (const section of sections) {
    if (section.getBoundingClientRect().top <= 125) active = section;
  }
  if (window.scrollY + window.innerHeight >= document.documentElement.scrollHeight - 8) active = sections[sections.length - 1];
  navigationLinks.forEach(link => {
    const selected = link.hash === '#' + active.id;
    link.classList.toggle('active', selected);
    if (selected) link.setAttribute('aria-current', 'location');
    else link.removeAttribute('aria-current');
  });
  framePending = false;
}
window.addEventListener('scroll', () => {
  if (!framePending) { window.requestAnimationFrame(updateActiveSection); framePending = true; }
}, {passive:true});
window.addEventListener('resize', updateActiveSection);
updateActiveSection();
const newsButton = document.querySelector('#news-toggle');
const olderNews = document.querySelector('#older-news');
if (newsButton && olderNews) newsButton.addEventListener('click', () => {
  const expanded = newsButton.getAttribute('aria-expanded') === 'true';
  olderNews.hidden = expanded;
  newsButton.setAttribute('aria-expanded', String(!expanded));
  newsButton.textContent = expanded ? 'Show more' : 'Show less';
});
