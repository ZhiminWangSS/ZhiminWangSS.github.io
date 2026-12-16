'use strict';
const menuButton = document.querySelector('.menu-toggle');
const navigation = document.querySelector('#navigation');
menuButton.hidden = false;
function closeMenu() {
  menuButton.setAttribute('aria-expanded', 'false');
  navigation.classList.remove('is-open');
}
menuButton.addEventListener('click', () => {
  const open = menuButton.getAttribute('aria-expanded') !== 'true';
  menuButton.setAttribute('aria-expanded', String(open));
  navigation.classList.toggle('is-open', open);
});
document.addEventListener('click', event => {
  if (!event.target.closest('.menu-toggle, .theme-toggle')) closeMenu();
});
document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && navigation.classList.contains('is-open')) { closeMenu(); menuButton.focus(); }
});

const themeButton = document.querySelector('.theme-toggle');
function setTheme(dark) {
  document.documentElement.dataset.theme = dark ? 'dark' : 'light';
  themeButton.setAttribute('aria-pressed', String(dark));
  document.querySelector('meta[name="theme-color"]').content = dark ? '#101622' : '#ffffff';
}
setTheme(document.documentElement.dataset.theme === 'dark');
themeButton.hidden = false;
themeButton.addEventListener('click', () => {
  setTheme(themeButton.getAttribute('aria-pressed') !== 'true');
  try { localStorage.setItem('theme', document.documentElement.dataset.theme); } catch {}
});

const filters = document.querySelector('.news-filters');
const updates = document.querySelectorAll('#news-list li');
const moreNews = document.querySelector('.news-more');
const previewLimit = 5;
function showNews(filter, expanded = false) {
  let count = 0;
  updates.forEach(item => {
    const matches = filter === 'all' || item.dataset.news === filter;
    if (matches) count++;
    item.hidden = !matches || (!expanded && count > previewLimit);
  });
  moreNews.hidden = count <= previewLimit;
  moreNews.setAttribute('aria-expanded', String(expanded));
  moreNews.textContent = expanded ? 'Show less' : `Show all ${count} updates`;
}
filters.hidden = false;
showNews('all');
filters.addEventListener('click', event => {
  const selected = event.target.closest('[data-filter]');
  if (!selected) return;
  filters.querySelectorAll('button').forEach(button => {
    button.setAttribute('aria-pressed', String(button === selected));
  });
  showNews(selected.dataset.filter);
});
moreNews.addEventListener('click', () => {
  const selected = filters.querySelector('[aria-pressed="true"]');
  showNews(selected.dataset.filter, moreNews.getAttribute('aria-expanded') !== 'true');
});

const dialog = document.querySelector('#figure-dialog');
document.querySelectorAll('[data-figure]').forEach(button => {
  button.addEventListener('click', () => {
    const image = document.querySelector('#expanded-figure');
    image.src = button.dataset.figure;
    image.alt = button.querySelector('img').alt;
    document.querySelector('#figure-caption').textContent = button.dataset.caption;
    dialog.showModal();
  });
});
document.querySelector('.dialog-close').addEventListener('click', () => dialog.close());
dialog.addEventListener('click', event => {
  if (event.target === dialog) {
    const rect = dialog.getBoundingClientRect();
    if (event.clientX < rect.left || event.clientX > rect.right || event.clientY < rect.top || event.clientY > rect.bottom) dialog.close();
  }
});
const video = document.querySelector('#demo-video');
const cover = document.querySelector('#play-demo');
const status = document.querySelector('#video-status');
let requestedTime = 0;
function startDemo(time = 0) {
  requestedTime = time;
  if (!video.getAttribute('src')) {
    video.muted = true;
    video.src = 'assets/videos/elf-demo-720p.mp4';
  }
  cover.hidden = true;
  video.hidden = false;
  if (video.readyState >= 1) video.currentTime = time;
  video.play().catch(() => {
    if (!video.error) status.textContent = 'Use the video controls to start playback.';
  });
}
video.addEventListener('loadedmetadata', () => { video.currentTime = requestedTime; });
video.addEventListener('playing', () => { status.textContent = ''; });
video.addEventListener('error', () => { status.textContent = 'Video could not load. Try the direct video link below.'; });
cover.addEventListener('click', () => startDemo());
const chapters = [...document.querySelectorAll('[data-time]')];
chapters.forEach(button => button.addEventListener('click', () => startDemo(Number(button.dataset.time))));
video.addEventListener('timeupdate', () => {
  const active = chapters.findLast(button => video.currentTime >= Number(button.dataset.time));
  chapters.forEach(button => {
    if (active === button) button.setAttribute('aria-current', 'time');
    else button.removeAttribute('aria-current');
  });
});

// On tall screens several links can lead to the same bottom scroll position.
const sections = Array.from(navigation.querySelectorAll('a'), link => ({
  link, section: document.querySelector(link.hash)
}));
let currentLink;
function highlightSection() {
  const atEnd = window.scrollY + window.innerHeight >= document.documentElement.scrollHeight - 2;
  let active = sections[0].link;
  for (const {link, section} of sections) {
    const top = section.getBoundingClientRect().top;
    if (!atEnd && top > 110) break;
    active = link;
    if (atEnd && link.hash === location.hash && top >= 74) break;
  }
  if (active === currentLink) return;
  currentLink?.removeAttribute('aria-current');
  active.setAttribute('aria-current', 'location');
  currentLink = active;
}
window.addEventListener('scroll', highlightSection, { passive: true });
window.addEventListener('hashchange', highlightSection);
window.addEventListener('resize', highlightSection);
window.addEventListener('load', highlightSection);
highlightSection();
