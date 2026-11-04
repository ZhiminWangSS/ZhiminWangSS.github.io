'use strict';
const menuButton = document.querySelector('.menu-toggle');
const navigation = document.querySelector('#navigation');
function closeMenu() {
  menuButton.setAttribute('aria-expanded', 'false');
  navigation.classList.remove('is-open');
}
menuButton.addEventListener('click', () => {
  const open = menuButton.getAttribute('aria-expanded') !== 'true';
  menuButton.setAttribute('aria-expanded', String(open));
  navigation.classList.toggle('is-open', open);
});
navigation.addEventListener('click', event => { if (event.target.closest('a')) closeMenu(); });
document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && navigation.classList.contains('is-open')) { closeMenu(); menuButton.focus(); }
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
  video.play().then(() => { status.textContent = 'Playing the robot navigation demo.'; }).catch(() => { status.textContent = 'Use the video controls to start playback.'; });
}
video.addEventListener('loadedmetadata', () => { video.currentTime = requestedTime; });
video.addEventListener('error', () => { status.textContent = 'Video could not load. Try the direct video link below.'; });
cover.addEventListener('click', () => startDemo());
document.querySelectorAll('[data-time]').forEach(button => button.addEventListener('click', () => startDemo(Number(button.dataset.time))));
if ('IntersectionObserver' in window) {
  const links = [...navigation.querySelectorAll('a')];
  const observer = new IntersectionObserver(entries => {
    entries.forEach(entry => {
      if (!entry.isIntersecting) return;
      links.forEach(link => {
        if (link.hash === `#${entry.target.id}`) link.setAttribute('aria-current', 'location');
        else link.removeAttribute('aria-current');
      });
    });
  }, { rootMargin: '-15% 0px -50% 0px' });
  links.forEach(link => { const section = document.querySelector(link.hash); if (section) observer.observe(section); });
}
