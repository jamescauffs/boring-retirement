// The 360 months on the home page. Thirty columns are years, twelve rows are months.
(function () {
  var root = document.getElementById("months");
  if (!root) return;
  var grid = document.getElementById("months-grid");
  var cursor = document.getElementById("months-cursor");
  var readout = document.getElementById("months-readout");
  var button = document.getElementById("months-btn");
  var MONTHS = ["January", "February", "March", "April", "May", "June", "July",
    "August", "September", "October", "November", "December"];
  var COLS = 30;
  var ROWS = 12;
  var resting = readout.textContent;
  var remarks = [
    "Nothing to report.",
    "Also nothing.",
    "Quiet.",
    "Uneventful, as intended.",
    "Still boring.",
    "You can keep checking. That is the idea."
  ];
  var checks = 0;
  var lastCell = -1;

  function place(col, row, travel) {
    var box = grid.getBoundingClientRect();
    var x = (col + 0.5) * (box.width / COLS);
    var y = (row + 0.5) * (box.height / ROWS);
    cursor.classList.toggle("is-travel", !!travel);
    cursor.style.transform = "translate(" + x.toFixed(2) + "px," + y.toFixed(2) + "px)";
    root.classList.add("is-active");
  }

  function label(col, row) {
    return "Year " + (col + 1) + ", " + MONTHS[row] + ".";
  }

  function cellFrom(event) {
    var box = grid.getBoundingClientRect();
    var col = Math.floor(((event.clientX - box.left) / box.width) * COLS);
    var row = Math.floor(((event.clientY - box.top) / box.height) * ROWS);
    if (col < 0 || col >= COLS || row < 0 || row >= ROWS) return null;
    return { col: col, row: row };
  }

  function point(event) {
    var cell = cellFrom(event);
    if (!cell) return;
    var id = cell.row * COLS + cell.col;
    if (id === lastCell) return;
    lastCell = id;
    place(cell.col, cell.row, false);
    readout.textContent = label(cell.col, cell.row) + " Nothing to report.";
  }

  grid.addEventListener("pointermove", point);
  grid.addEventListener("pointerdown", point);
  grid.addEventListener("pointerleave", function (event) {
    if (event.pointerType !== "mouse") return;
    lastCell = -1;
    root.classList.remove("is-active");
    readout.textContent = resting;
  });

  button.addEventListener("click", function () {
    var col = Math.floor(Math.random() * COLS);
    var row = Math.floor(Math.random() * ROWS);
    lastCell = row * COLS + col;
    place(col, row, root.classList.contains("is-active"));
    readout.textContent = label(col, row) + " " + remarks[checks % remarks.length];
    checks += 1;
  });

  window.addEventListener("resize", function () {
    lastCell = -1;
    root.classList.remove("is-active");
  });

  var lead = document.getElementById("months-lead");
  var lastLead = lead ? lead.innerHTML : "";
  document.addEventListener("gap:change", function (event) {
    if (!lead || event.detail === lastLead) return;
    lastLead = event.detail;
    lead.innerHTML = event.detail;
    root.classList.remove("is-sweep");
    void root.offsetWidth;
    root.classList.add("is-sweep");
  });
})();

// Monthly gap: essentials minus the income that already arrives on its own.
(function () {
  var form = document.getElementById("gap-form");
  if (!form) return;
  var month = document.getElementById("gap-month");
  var year = document.getElementById("gap-year");
  var life = document.getElementById("gap-life");
  var money = new Intl.NumberFormat("en-US", { maximumFractionDigits: 0 });

  function read(id) {
    var raw = String(document.getElementById(id).value).replace(/[^0-9.]/g, "");
    var n = parseFloat(raw);
    return isFinite(n) && n > 0 ? n : 0;
  }

  // Only formatted numbers go into the markup below, never what was typed.
  function update() {
    var essentials = read("essentials");
    var gap = Math.max(0, essentials - read("social") - read("pension"));
    var line;
    month.textContent = "$" + money.format(gap);
    if (essentials === 0) {
      year.textContent = "Enter your monthly essentials to see the gap.";
      life.textContent = "";
      line = "Thirty years is 360 months. Enter your essentials to see what comes due in each one.";
    } else if (gap === 0) {
      year.textContent = "Your essentials look covered.";
      life.textContent = "Sometimes the right amount of insurance is none.";
      line = "Thirty years is 360 months. Your essentials look covered in every one of them.";
    } else {
      year.textContent = "About $" + money.format(gap * 12) + " a year.";
      life.textContent = "Over 360 months of retirement: about $" + money.format(gap * 360) + ".";
      line = "Thirty years is 360 months. Your <strong>$" + money.format(gap) +
        "</strong> gap comes due in every one of them.";
    }
    life.hidden = !life.textContent;
    document.dispatchEvent(new CustomEvent("gap:change", { detail: line }));
  }

  form.addEventListener("input", update);
  form.addEventListener("submit", function (event) { event.preventDefault(); });
  form.addEventListener("focusout", function (event) {
    var input = event.target;
    if (!input || input.tagName !== "INPUT") return;
    input.value = money.format(read(input.id));
  });
  update();
})();

// Contact form. Messages go to the form service named in data-endpoint.
(function () {
  var form = document.getElementById("contact-form");
  if (!form) return;
  var note = document.getElementById("form-note");
  function say(text) {
    note.textContent = text;
    note.hidden = false;
    note.focus();
  }
  // Agreeing to calls and texts only makes sense with a number to call.
  var consent = document.getElementById("consent");
  var phone = document.getElementById("phone");
  function syncPhone() {
    phone.required = consent.checked;
    phone.setCustomValidity(consent.checked && !phone.value.trim() ? "Add a phone number, or untick the calls and texts box." : "");
  }
  consent.addEventListener("change", syncPhone);
  phone.addEventListener("input", syncPhone);

  form.addEventListener("submit", function (event) {
    event.preventDefault();
    syncPhone();
    if (!form.checkValidity()) {
      form.reportValidity();
      return;
    }
    var endpoint = form.getAttribute("data-endpoint");
    if (!endpoint) {
      say("This form is not connected yet, so nothing was sent. For now, email james@boringretirement.com.");
      return;
    }
    var payload = new FormData(form);
    if (!consent.checked) payload.append("calls_texts_consent", "NOT given (box left empty). Reply by email only.");
    var button = form.querySelector("button[type=submit]");
    button.disabled = true;
    fetch(endpoint, {
      method: "POST",
      headers: { Accept: "application/json" },
      body: payload
    })
      .then(function (response) {
        if (!response.ok) throw new Error("Request failed");
        form.reset();
        say("Thanks. Your message is on its way, and I'll reply within one business day.");
      })
      .catch(function () {
        say("Something went wrong and your message was not sent. Please email james@boringretirement.com instead.");
      })
      .then(function () { button.disabled = false; });
  });
})();

// Hero portrait: leans a little toward the pointer.
(function () {
  var fig = document.getElementById("tilt");
  if (!fig || !window.matchMedia) return;
  if (!window.matchMedia("(hover: hover) and (pointer: fine)").matches) return;
  if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  var card = fig.querySelector(".card");
  var hero = fig.closest(".hero, .page-hero");
  if (!hero) return;
  hero.addEventListener("pointermove", function (event) {
    var box = hero.getBoundingClientRect();
    var x = (event.clientX - box.left) / box.width - 0.5;
    var y = (event.clientY - box.top) / box.height - 0.5;
    card.style.setProperty("--ry", (-10 + x * 14).toFixed(2) + "deg");
    card.style.setProperty("--rx", (4 - y * 10).toFixed(2) + "deg");
  });
  hero.addEventListener("pointerleave", function () {
    card.style.removeProperty("--ry");
    card.style.removeProperty("--rx");
  });
})();
