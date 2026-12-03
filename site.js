// Video thumbnails that load the YouTube player only when clicked.
document.querySelectorAll(".video[data-yt]").forEach(function (el) {
  var id = el.dataset.yt;
  var title = el.dataset.title || "Video";
  el.innerHTML =
    '<img src="https://i.ytimg.com/vi/' + id + '/hqdefault.jpg" alt="' + title + '" loading="lazy">' +
    '<button class="play" aria-label="Play: ' + title + '"></button>';
  el.addEventListener("click", function () {
    el.innerHTML =
      '<iframe src="https://www.youtube-nocookie.com/embed/' + id + '?autoplay=1" title="' + title +
      '" allow="autoplay; encrypted-media; picture-in-picture" allowfullscreen></iframe>';
  }, { once: true });
});
