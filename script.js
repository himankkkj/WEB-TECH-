(function () {
  "use strict";
  // Inside Google Sites (an iframe) hide this site's own menu and footer.
  try { if (window.self !== window.top) document.documentElement.classList.add("embedded"); }
  catch (e) { document.documentElement.classList.add("embedded"); }

  var bar = document.getElementById("topbar");
  var tog = document.getElementById("navToggle");
  if (tog) tog.addEventListener("click", function () {
    var open = bar.classList.toggle("open");
    tog.setAttribute("aria-expanded", open ? "true" : "false");
  });
})();
