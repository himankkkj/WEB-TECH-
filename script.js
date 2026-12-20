/* Web Technologies Portfolio — shared interactions */
(function () {
  "use strict";

  /* when embedded in an iframe (e.g. Google Sites), hide the site's own nav + footer
     so only the page content shows; direct view keeps the full nav */
  try { if (window.self !== window.top) document.documentElement.classList.add("embedded"); }
  catch (e) { document.documentElement.classList.add("embedded"); }

  /* mobile nav */
  var bar = document.getElementById("topbar");
  var tog = document.getElementById("navToggle");
  if (tog) tog.addEventListener("click", function () { bar.classList.toggle("open"); });

  /* local time in status strip (IST) */
  var clock = document.getElementById("clock");
  if (clock) {
    var tick = function () {
      try {
        clock.textContent = new Intl.DateTimeFormat("en-GB", {
          hour: "2-digit", minute: "2-digit", hour12: false, timeZone: "Asia/Kolkata"
        }).format(new Date()) + " IST";
      } catch (e) { clock.textContent = ""; }
    };
    tick(); setInterval(tick, 30000);
  }

  /* copy email */
  var ce = document.getElementById("copyEmail");
  if (ce) {
    ce.addEventListener("click", function () {
      var em = ce.getAttribute("data-email") || "";
      var lbl = document.getElementById("copyLabel");
      var done = function () { if (lbl) { var o = lbl.textContent; lbl.textContent = "Copied ✓"; setTimeout(function(){ lbl.textContent = o; }, 1600); } };
      if (navigator.clipboard) navigator.clipboard.writeText(em).then(done, done); else done();
    });
  }

  /* reveal on scroll */
  var rev = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } });
    }, { threshold: 0.1, rootMargin: "0px 0px -6% 0px" });
    rev.forEach(function (el) { io.observe(el); });
  } else { rev.forEach(function (el) { el.classList.add("in"); }); }

  /* skill bars */
  var bars = document.querySelectorAll(".bar span");
  if (bars.length && "IntersectionObserver" in window) {
    var bo = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.style.width = (e.target.getAttribute("data-w") || 0) + "%"; bo.unobserve(e.target); } });
    }, { threshold: 0.4 });
    bars.forEach(function (b) { bo.observe(b); });
  } else { bars.forEach(function (b) { b.style.width = (b.getAttribute("data-w") || 0) + "%"; }); }

  /* diagram lightbox */
  var lb = document.getElementById("lightbox");
  if (lb) {
    var img = document.getElementById("lbImg"), cap = document.getElementById("lbCap");
    document.querySelectorAll(".shot, .zoom").forEach(function (s) {
      s.addEventListener("click", function () {
        img.src = s.getAttribute("data-full"); img.alt = s.getAttribute("data-title");
        cap.textContent = s.getAttribute("data-title"); lb.classList.add("open");
        document.body.style.overflow = "hidden";
      });
    });
    var close = function () { lb.classList.remove("open"); img.src = ""; document.body.style.overflow = ""; };
    lb.addEventListener("click", function (e) { if (e.target === lb || e.target === img) close(); });
    var x = document.getElementById("lbClose"); if (x) x.addEventListener("click", close);
    document.addEventListener("keydown", function (e) { if (e.key === "Escape") close(); });
  }
})();
