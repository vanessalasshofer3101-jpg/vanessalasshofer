// Link page: a guide opens after a name and a WhatsApp number. The answer is appended to a sheet (the receiver
// only ever appends a row and returns nothing readable), then the guide opens on the page. No email anywhere.
// Without JavaScript a guide link opens WhatsApp with the request written out.
(function () {
  var C = window.VL;
  if (!C) return;
  var loaded = Date.now();
  var KEY = "vl-contact";
  var me = null;
  try { me = JSON.parse(localStorage.getItem(KEY) || "null"); } catch (e) {}
  if (me && (!me.name || !me.phone)) me = null;

  var links = Array.prototype.slice.call(document.querySelectorAll("a[data-g]"));
  var sheet = document.getElementById("sheet");
  var form = document.getElementById("sh-form");
  var done = document.getElementById("sh-done");
  var sel = document.getElementById("sh-dial");
  var err = form.querySelector(".sh-err");
  var current = null, dialTouched = false, lastFocus = null;

  // Flag, dial code, country code.
  var DIAL = [["🇦🇺","61","AU"],["🇺🇸","1","US"],["🇬🇧","44","GB"],["🇩🇪","49","DE"],["🇦🇹","43","AT"],["🇨🇭","41","CH"],["🇳🇱","31","NL"],
    ["🇫🇷","33","FR"],["🇸🇬","65","SG"],["🇮🇩","62","ID"],["🇨🇦","1","CA"],["🇳🇿","64","NZ"],["🇮🇪","353","IE"],["🇸🇪","46","SE"],["🇳🇴","47","NO"],
    ["🇩🇰","45","DK"],["🇫🇮","358","FI"],["🇧🇪","32","BE"],["🇪🇸","34","ES"],["🇮🇹","39","IT"],["🇵🇹","351","PT"],["🇵🇱","48","PL"],["🇨🇿","420","CZ"],
    ["🇷🇺","7","RU"],["🇺🇦","380","UA"],["🇹🇷","90","TR"],["🇦🇪","971","AE"],["🇸🇦","966","SA"],["🇶🇦","974","QA"],["🇮🇱","972","IL"],["🇿🇦","27","ZA"],
    ["🇮🇳","91","IN"],["🇨🇳","86","CN"],["🇭🇰","852","HK"],["🇹🇼","886","TW"],["🇯🇵","81","JP"],["🇰🇷","82","KR"],["🇲🇾","60","MY"],["🇹🇭","66","TH"],
    ["🇵🇭","63","PH"],["🇻🇳","84","VN"],["🇧🇷","55","BR"],["🇲🇽","52","MX"],["🇦🇷","54","AR"],["🇨🇱","56","CL"],["🇨🇴","57","CO"],["🇬🇷","30","GR"],
    ["🇷🇴","40","RO"],["🇭🇺","36","HU"],["🇭🇷","385","HR"],["🇪🇪","372","EE"],["🇱🇻","371","LV"],["🇱🇹","370","LT"],["🇱🇺","352","LU"],["🇮🇸","354","IS"],
    ["🇲🇹","356","MT"],["🇨🇾","357","CY"],["🇰🇿","7","KZ"],["🇳🇬","234","NG"],["🇰🇪","254","KE"],["🇪🇬","20","EG"]];
  DIAL.forEach(function (c) {
    var o = document.createElement("option");
    o.value = "+" + c[1];
    o.textContent = c[0] + " +" + c[1];
    o.setAttribute("data-cc", c[2]);
    sel.appendChild(o);
  });
  // Start on the visitor's own country when the phone's language says which one it is (en-AU, de-AT, ...).
  (function () {
    var cc = ((navigator.language || "").split("-")[1] || "").toUpperCase();
    var o = cc && sel.querySelector('option[data-cc="' + cc + '"]');
    if (o) o.selected = true;
  })();
  sel.addEventListener("change", function () { dialTouched = true; });

  function wa(text) { return "https://wa.me/" + C.wa + "?text=" + encodeURIComponent(text); }
  function first(name) { var f = (name.split(/\s+/)[0] || name).trim(); return f.charAt(0).toUpperCase() + f.slice(1); }
  function pdf(key) { return C.base + C.guides[key].f; }

  function isIndonesian(dial, digits) {
    if (dial === "+62") return true;
    if (/^62\d{8,}$/.test(digits)) return true;
    if (!dialTouched && /^08\d{7,11}$/.test(digits)) return true;
    return false;
  }

  // One row per person per guide. text/plain keeps it a simple request (her receiver cannot answer a preflight);
  // keepalive lets it finish when the guide takes over the tab.
  function save(key, again) {
    if (!C.endpoint || !me) return;
    if (!me.g) me.g = [];
    if (me.g.indexOf(key) > -1) return;
    me.g.push(key);
    try { localStorage.setItem(KEY, JSON.stringify(me)); } catch (e) {}
    var d = { name: me.name, phone: me.phone, email: "", budget: "Free guide", timeline: C.guides[key].t.slice(0, 40),
      hp: form.elements.company.value, ms: again ? Math.max(3000, Date.now() - loaded) : Date.now() - loaded,
      ref: document.referrer.slice(0, 200), page: (location.origin + location.pathname + "#" + key).slice(0, 200) };
    try {
      fetch(C.endpoint, { method: "POST", mode: "no-cors", keepalive: true, headers: { "Content-Type": "text/plain;charset=utf-8" }, body: JSON.stringify(d) })["catch"](function () {});
    } catch (e) {}
  }

  // Once we know who they are, every guide is a plain link to the file.
  function unlock() {
    links.forEach(function (a) {
      a.href = pdf(a.getAttribute("data-g"));
      a.target = "_blank";
      var g = a.querySelector(".get");
      if (g) g.innerHTML = "Open the guide &rarr;";
    });
  }

  function open(key) {
    current = key;
    lastFocus = document.activeElement;
    document.getElementById("sh-t").textContent = C.guides[key].t;
    form.hidden = false; done.hidden = true; err.textContent = "";
    sheet.hidden = false;
    document.body.classList.add("lock");
    if (window.matchMedia("(min-width: 40rem)").matches) setTimeout(function () { try { form.elements.name.focus(); } catch (e) {} }, 120);
  }
  function close() {
    sheet.hidden = true;
    document.body.classList.remove("lock");
    if (lastFocus && lastFocus.focus) try { lastFocus.focus(); } catch (e) {}
  }

  links.forEach(function (a) {
    a.addEventListener("click", function (e) {
      var key = a.getAttribute("data-g");
      if (me) { save(key, true); return; }       // the link already points at the file
      e.preventDefault();
      open(key);
    });
  });
  sheet.addEventListener("click", function (e) { if (e.target.closest("[data-close]")) close(); });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape" && !sheet.hidden) close(); });

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    var name = form.elements.name.value.trim();
    var raw = form.elements.phone.value.trim();
    var digits = raw.replace(/[^0-9]/g, "");
    if (name.length < 2) { err.textContent = "Please enter your name."; form.elements.name.focus(); return; }
    if (digits.length < 6) { err.textContent = "Please enter your WhatsApp number."; form.elements.phone.focus(); return; }
    if (digits.length > 15) { err.textContent = "That number is too long."; form.elements.phone.focus(); return; }
    // Someone who typed the whole number with + or 00 already gave the country code.
    var full = /^(\+|00)/.test(raw) ? raw : sel.value + " " + raw;
    me = { name: name.slice(0, 80), phone: full.slice(0, 40), g: [] };
    var indo = isIndonesian(/^(\+|00)/.test(raw) ? "" : sel.value, digits.replace(/^00/, ""));
    save(current, false);
    unlock();

    document.getElementById("sh-d").textContent = "Here it is, " + first(name) + ".";
    document.getElementById("sh-n").textContent = C.guides[current].t;
    document.getElementById("sh-open").href = pdf(current);
    var alt = document.getElementById("sh-wa");
    alt.href = wa("Hi Vanessa, I'm " + first(name) + ". Could you send me your guide “" + C.guides[current].t + "”?");
    alt.hidden = indo;                          // Indonesian numbers stay in the sheet only
    form.hidden = true; done.hidden = false;
  });
  document.getElementById("sh-open").addEventListener("click", function () { setTimeout(close, 400); });

  if (me) unlock();

  var w = document.getElementById("wa"), f = document.getElementById("fix");
  if (w && f && window.IntersectionObserver) new IntersectionObserver(function (e) { f.classList.toggle("on", !e[0].isIntersecting); }).observe(w);
})();
