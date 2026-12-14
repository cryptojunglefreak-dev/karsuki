/* KARSUKI "Buy now": customer picks option + delivery country, sees price + shipping,
   then goes to the matching Stripe Payment Link (Stripe-hosted, secure checkout).
   No server: every product x shipping-zone has its own fixed-price Stripe link, and each
   link only accepts delivery addresses in its own zone, so prices cannot be tampered with. */
(function () {
  // "Buy now" on product cards (cards are links): go to the product page and open checkout
  document.addEventListener("click", function (e) {
    var b = e.target.closest && e.target.closest("[data-buy-href]");
    if (!b) return;
    e.preventDefault(); e.stopPropagation();
    window.location.href = b.getAttribute("data-buy-href");
  }, true);
  document.addEventListener("keydown", function (e) {
    var b = e.target.closest && e.target.closest("[data-buy-href]");
    if (b && (e.key === "Enter" || e.key === " ")) { e.preventDefault(); window.location.href = b.getAttribute("data-buy-href"); }
  });

  var C = window.KARSUKI_PAY;
  var dlg = document.getElementById("buy-dialog");
  if (!C || !C.links || !dlg) return;

  var f = dlg.querySelector("form");
  var selOpt = f.querySelector("[name=option]");
  var selC = f.querySelector("[name=country]");
  var sumP = dlg.querySelector("[data-sum=product]");
  var sumS = dlg.querySelector("[data-sum=shipping]");
  var sumT = dlg.querySelector("[data-sum=total]");
  var msg = dlg.querySelector(".buy-msg");
  var pay = dlg.querySelector("[data-pay]");
  var money;
  try { money = new Intl.NumberFormat(C.lang, { style: "currency", currency: "EUR", maximumFractionDigits: 0 }); }
  catch (e) { money = { format: function (v) { return "€" + v; } }; }

  var zoneOf = {};
  Object.keys(C.zones).forEach(function (z) { C.zones[z].forEach(function (c) { zoneOf[c] = z; }); });

  var names;
  try { names = new Intl.DisplayNames([C.lang], { type: "region" }); } catch (e) { names = null; }
  Object.keys(zoneOf).map(function (c) { return { c: c, n: names ? names.of(c) : c }; })
    .sort(function (a, b) { return a.n.localeCompare(b.n, C.lang); })
    .forEach(function (x) { var o = document.createElement("option"); o.value = x.c; o.textContent = x.n; selC.appendChild(o); });
  try {
    var guess = ((navigator.language || "").split("-")[1] || "").toUpperCase();
    if (zoneOf[guess]) selC.value = guess;
  } catch (e) {}

  function tierOf(kg) {
    for (var i = 0; i < C.tiers.length; i++) if (kg <= C.tiers[i]) return i;
    return -1;
  }
  function current() {
    var o = selOpt.options[selOpt.selectedIndex];
    var key = selOpt.value, zone = zoneOf[selC.value];
    var price = parseInt(o.getAttribute("data-price"), 10);
    if (!zone) return { price: price };
    var t = tierOf(C.weights[key]);
    var ship = C.rates[zone][t];
    if ((C.bulky || []).indexOf(key) >= 0) ship += Math.round(ship * (C.surcharge || 0) / 100 / 5) * 5;
    return { price: price, zone: zone, ship: ship, key: key, url: C.worker ? C.worker : (C.links[key] || {})[zone] };
  }
  function refresh() {
    var q = current();
    msg.textContent = ""; msg.className = "buy-msg";
    sumP.textContent = money.format(q.price);
    if (!q.zone) { sumS.textContent = "—"; sumT.textContent = "—"; pay.disabled = true; return; }
    sumS.textContent = money.format(q.ship);
    sumT.textContent = money.format(q.price + q.ship);
    pay.disabled = !q.url;
  }
  [selOpt, selC].forEach(function (el) { el.addEventListener("change", refresh); });

  document.querySelectorAll("[data-buy-open]").forEach(function (b) {
    b.addEventListener("click", function (e) {
      e.preventDefault();
      if (typeof dlg.showModal === "function") dlg.showModal(); else dlg.setAttribute("open", "");
      refresh();
    });
  });
  dlg.querySelectorAll("[data-buy-close]").forEach(function (b) {
    b.addEventListener("click", function () { dlg.close ? dlg.close() : dlg.removeAttribute("open"); });
  });
  dlg.addEventListener("click", function (e) { if (e.target === dlg && dlg.close) dlg.close(); });

  if (window.location.hash === "#buy") {
    setTimeout(function () {
      var btn = document.querySelector("[data-buy-open]");
      if (btn) btn.click();
    }, 300);
  }

  f.addEventListener("submit", function (e) {
    e.preventDefault();
    var q = current();
    if (!q.url) { refresh(); return; }
    try { localStorage.setItem("karsuki_lang", C.lang); } catch (err) {}
    pay.disabled = true;
    if (!C.worker) { window.location.href = q.url; return; }
    // checkout through the KARSUKI Cloudflare Worker (prices + shipping recalculated there)
    fetch(C.worker, { method: "POST", headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ action: "checkout", lang: C.lang, country: selC.value,
                             items: [{ key: C.kid + ":" + q.key, qty: 1 }] }) })
      .then(function (r) { return r.json().catch(function () { return {}; }); })
      .then(function (d) { if (d && d.url) { window.location.href = d.url; return; } throw d || {}; })
      .catch(function () { pay.disabled = false; msg.textContent = C.msgErr || "Error"; msg.className = "buy-msg err"; });
  });
})();
