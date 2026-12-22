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

  // Assignment page: file tabs that load source code, and Run buttons.
  document.querySelectorAll(".code-viewer").forEach(function (viewer) {
    var out = viewer.querySelector("code");
    var tabs = viewer.querySelectorAll("[data-src]");
    function open(tab) {
      tabs.forEach(function (t) { t.setAttribute("aria-selected", t === tab ? "true" : "false"); });
      out.textContent = "Loading...";
      fetch(tab.dataset.src).then(function (r) { return r.text(); })
        .then(function (text) { out.textContent = text; viewer.querySelector("pre").scrollTop = 0; })
        .catch(function () { out.textContent = "Could not load " + tab.dataset.src; });
    }
    tabs.forEach(function (t) { t.addEventListener("click", function () { open(t); }); });
    if (tabs.length) open(tabs[0]);
  });

  document.querySelectorAll("[data-run]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var box = btn.closest("section").querySelector(".run-out");
      box.hidden = false;
      box.querySelector("iframe").src = btn.dataset.run + "?run=" + Date.now(); // fresh start each time
      btn.textContent = "Run again";
      box.scrollIntoView({ behavior: "smooth", block: "start" });
    });
  });
})();
