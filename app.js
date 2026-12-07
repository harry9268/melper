(function () {
  "use strict";
  var WA = "34699648163";

  // Buscador y filtro por sector (portada)
  var grid = document.getElementById("grid");
  if (grid) {
    var q = document.getElementById("q");
    var empty = document.getElementById("empty");
    var chips = document.querySelectorAll(".chip");
    var sector = "";
    var norm = function (s) { return (s || "").toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, ""); };
    var apply = function () {
      var term = norm(q.value.trim());
      var shown = 0;
      grid.querySelectorAll(".pcard").forEach(function (c) {
        var txt = norm(c.getAttribute("data-search"));
        var ok = (!term || term.split(/\s+/).every(function (w) { return txt.indexOf(w) > -1; })) &&
                 (!sector || txt.indexOf(norm(sector)) > -1);
        c.hidden = !ok;
        if (ok) shown++;
      });
      empty.hidden = shown > 0;
    };
    q.addEventListener("input", apply);
    q.form.addEventListener("submit", function (e) {
      e.preventDefault();
      apply();
      document.getElementById("productos").scrollIntoView({ behavior: "smooth" });
    });
    chips.forEach(function (ch) {
      ch.addEventListener("click", function () {
        chips.forEach(function (x) { x.classList.remove("is-on"); });
        ch.classList.add("is-on");
        sector = ch.getAttribute("data-sector");
        apply();
      });
    });
  }

  // Formulario de recambios -> WhatsApp
  var rec = document.getElementById("rec-form");
  if (rec) {
    rec.addEventListener("submit", function (e) {
      e.preventDefault();
      var f = rec.elements;
      var msg = "Hola Melper, busco un recambio.\n" +
        "Referencia o pieza: " + f.ref.value.trim() + "\n" +
        (f.modelo.value.trim() ? "Modelo de la máquina: " + f.modelo.value.trim() + "\n" : "") +
        "Nombre: " + f.nombre.value.trim() + "\n" +
        "Isla: " + f.isla.value;
      window.open("https://wa.me/" + WA + "?text=" + encodeURIComponent(msg), "_blank", "noopener");
    });
  }
})();
