(function () {
  "use strict";

  var countInput = document.querySelector("#crt-count");
  var rowsBox = document.querySelector("#crt-rows");
  var clearBtn = document.querySelector("#crt-clear");
  var form = document.querySelector("#crt-form");
  var resultEl = document.querySelector("#crt-result");
  var stepsEl = document.querySelector("#crt-steps");

  function makeRow(idx) {
    var row = document.createElement("div");
    row.className = "crt-row";

    var r = document.createElement("input");
    r.type = "text";
    r.className = "crt-r";
    r.placeholder = "r" + idx + " (remainder)";

    var m = document.createElement("input");
    m.type = "text";
    m.className = "crt-m";
    m.placeholder = "m" + idx + " (modulus)";

    row.appendChild(r);
    row.appendChild(m);
    return row;
  }

  function syncRows() {
    var n = parseInt(countInput.value, 10);
    if (isNaN(n)) { return; }
    n = Math.max(1, Math.min(7, n));
    countInput.value = n;

    while (rowsBox.children.length < n) {
      rowsBox.appendChild(makeRow(rowsBox.children.length + 1));
    }
    while (rowsBox.children.length > n) {
      rowsBox.removeChild(rowsBox.lastElementChild);
    }
  }

  syncRows();
  countInput.addEventListener("input", syncRows);

  clearBtn.addEventListener("click", function () {
    rowsBox.querySelectorAll("input").forEach(function (i) { i.value = ""; });
    resultEl.textContent = "—";
    stepsEl.textContent = "";
  });

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    var remainders = Array.from(rowsBox.querySelectorAll(".crt-r")).map(function (i) { return i.value.trim(); });
    var moduli = Array.from(rowsBox.querySelectorAll(".crt-m")).map(function (i) { return i.value.trim(); });

    fetch("/api/crt", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ remainders: remainders, moduli: moduli })
    })
      .then(function (res) { return res.json(); })
      .then(function (data) {
        resultEl.textContent = data.result || "—";
        stepsEl.textContent = data.steps || "";
      })
      .catch(function () {
        resultEl.textContent = "Server error";
        stepsEl.textContent = "Could not reach Flask. Make sure app.py is running.";
      });
  });
})();