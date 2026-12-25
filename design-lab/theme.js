(function () {
  const theme = new URLSearchParams(location.search).get("theme") === "light" ? "light" : "dark";
  document.documentElement.dataset.theme = theme;
  const apply = function () {
    document.querySelectorAll("img[data-light][data-dark]").forEach(function (img) {
      img.src = img.dataset[theme];
    });
  };
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", apply);
  } else {
    apply();
  }
})();
