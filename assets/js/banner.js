// Hides any banner whose data-hide-after time has passed, such as the next
// Code Club banner once that session is over. Each banner's include loads
// this straight after the banner, so it's hidden before it's ever shown;
// loading it more than once on a page is harmless.
(function () {
  document.querySelectorAll('.banner[data-hide-after]').forEach(function (banner) {
    if (Date.now() > new Date(banner.dataset.hideAfter).getTime()) {
      banner.style.display = 'none';
    }
  });
})();
