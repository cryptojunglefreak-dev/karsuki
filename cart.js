/* KARSUKI cart: items are kept in this browser (localStorage). Shipping = rate of the
   delivery zone for the TOTAL weight of the cart, + surcharge for bulky parts (same rule
   as the single "Buy now" and the Cloudflare Worker).
   "Pay by card" sends only product keys, quantities and the country to the KARSUKI
   Cloudflare Worker, which recalculates everything with the real prices and returns a
   Stripe Checkout page. */
(function () {
  var C = window.KARSUKI_CART;
  var drawer = document.getElementById("cart");
  if (!C || !drawer) return;

  var KEY = "karsuki_cart_v1", CKEY = "karsuki_country";
  var ov = document.querySelector("[data-cart-ov]");
  var list = drawer.querySelector("[data-cart-list]");
  var empty = drawer.querySelector("[data-cart-empty]");
  var foot = drawer.querySelector("[data-cart-foot]");
  var selC = drawer.querySelector("[data-cart-country]");
  var sumP = drawer.querySelector("[data-cart-sum=products]");
  var sumS = drawer.querySelector("[data-cart-sum=shipping]");
  var sumT = drawer.querySelector("[data-cart-sum=total]");
  var msg = drawer.querySelector("[data-cart-msg]");
  var pay = drawer.querySelector("[data-cart-pay]");
  var toast = document.querySelector("[data-cart-toast]");
  var money;
  try { money = new Intl.NumberFormat(C.lang, { style: "currency", currency: "EUR", maximumFractionDigits: 0 }); }
  catch (e) { money = { format: function (v) { return "€" + v; } }; }

  function load() {
    try {
      var a = JSON.parse(localStorage.getItem(KEY) || "[]");
      return Array.isArray(a) ? a.filter(function (x) { return x && C.items[x.k] && x.q >= 1; }) : [];
    } catch (e) { return []; }
  }
  function save(a) { try { localStorage.setItem(KEY, JSON.stringify(a)); } catch (e) {} }
  var cart = load();

  // clear the cart after a successful payment
  if (/order-confirmed/.test(location.pathname) && /session_id=/.test(location.search)) { cart = []; save(cart); }

  // countries
  var zoneOf = {};
  Object.keys(C.zones).forEach(function (z) { C.zones[z].forEach(function (c) { zoneOf[c] = z; }); });
  var names;
  try { names = new Intl.DisplayNames([C.lang], { type: "region" }); } catch (e) { names = null; }
  Object.keys(zoneOf).map(function (c) { return { c: c, n: names ? names.of(c) : c }; })
    .sort(function (a, b) { return a.n.localeCompare(b.n, C.lang); })
    .forEach(function (x) { var o = document.createElement("option"); o.value = x.c; o.textContent = x.n; selC.appendChild(o); });
  var saved = ""; try { saved = localStorage.getItem(CKEY) || ""; } catch (e) {}
  if (!zoneOf[saved]) { try { saved = ((navigator.language || "").split("-")[1] || "").toUpperCase(); } catch (e) { saved = ""; } }
  if (zoneOf[saved]) selC.value = saved;

  function tierOf(kg) { for (var i = 0; i < C.tiers.length; i++) if (kg <= C.tiers[i]) return i; return -1; }
  function el(tag, cls, txt) { var e = document.createElement(tag); if (cls) e.className = cls; if (txt != null) e.textContent = txt; return e; }

  function totals() {
    var sub = 0, kg = 0, bkg = 0, bulky = C.bulky || [];
    cart.forEach(function (x) { var d = C.items[x.k]; sub += d.p * x.q; kg += d.kg * x.q; if (bulky.indexOf(x.k) >= 0) bkg += d.kg * x.q; });
    var zone = zoneOf[selC.value], tier = tierOf(kg), ship = null;
    if (zone && tier >= 0) {
      ship = C.rates[zone][tier];
      // bulky parts (bumpers, side skirts): + surcharge % of their own shipping, rounded to 5 EUR
      if (bkg > 0) ship += Math.round(C.rates[zone][tierOf(bkg)] * (C.surcharge || 0) / 100 / 5) * 5;
    }
    return { sub: sub, kg: kg, zone: zone, tier: tier, ship: ship };
  }

  function render() {
    var n = cart.reduce(function (s, x) { return s + x.q; }, 0);
    document.querySelectorAll("[data-cart-count]").forEach(function (b) { b.textContent = n; b.hidden = n === 0; });
    list.innerHTML = "";
    cart.forEach(function (x, i) {
      var d = C.items[x.k];
      var li = el("li", "cart-item");
      var a = el("a", "ci-img"); a.href = d.url; var im = el("img"); im.src = d.img; im.alt = ""; a.appendChild(im);
      var info = el("div", "ci-info");
      var nm = el("a", "ci-name", d.n); nm.href = d.url;
      var pr = el("span", "ci-price", money.format(d.p));
      var qty = el("div", "ci-qty");
      var minus = el("button", "ci-q", "−"); minus.type = "button"; minus.setAttribute("aria-label", "−1");
      var val = el("span", "ci-v", String(x.q));
      var plus = el("button", "ci-q", "+"); plus.type = "button"; plus.setAttribute("aria-label", "+1");
      var rm = el("button", "ci-rm", C.msg.remove); rm.type = "button";
      minus.onclick = function () { if (x.q > 1) { x.q--; save(cart); render(); } else { cart.splice(i, 1); save(cart); render(); } };
      plus.onclick = function () { if (x.q < 10) { x.q++; save(cart); render(); } };
      rm.onclick = function () { cart.splice(i, 1); save(cart); render(); };
      qty.appendChild(minus); qty.appendChild(val); qty.appendChild(plus); qty.appendChild(rm);
      info.appendChild(nm); info.appendChild(pr); info.appendChild(qty);
      var line = el("span", "ci-line", money.format(d.p * x.q));
      li.appendChild(a); li.appendChild(info); li.appendChild(line);
      list.appendChild(li);
    });
    empty.hidden = cart.length > 0;
    foot.hidden = cart.length === 0;
    msg.textContent = ""; msg.className = "buy-msg";
    var t = totals();
    sumP.textContent = money.format(t.sub);
    if (!t.zone) { sumS.textContent = "—"; sumT.textContent = "—"; pay.disabled = true; if (cart.length) msg.textContent = C.msg.choose; return; }
    if (t.tier < 0) { sumS.textContent = "—"; sumT.textContent = "—"; pay.disabled = true; msg.textContent = C.msg.heavy; msg.className = "buy-msg err"; return; }
    sumS.textContent = money.format(t.ship);
    sumT.textContent = money.format(t.sub + t.ship);
    pay.disabled = !cart.length;
  }

  function open() {
    render();
    drawer.classList.add("open"); drawer.setAttribute("aria-hidden", "false");
    if (ov) { ov.hidden = false; requestAnimationFrame(function () { ov.classList.add("open"); }); }
    document.documentElement.classList.add("cart-lock");
  }
  function close() {
    drawer.classList.remove("open"); drawer.setAttribute("aria-hidden", "true");
    if (ov) { ov.classList.remove("open"); setTimeout(function () { ov.hidden = true; }, 250); }
    document.documentElement.classList.remove("cart-lock");
  }
  var toastT;
  function showToast(text) {
    if (!toast) return;
    toast.textContent = "✓ " + text; toast.classList.add("show");
    clearTimeout(toastT); toastT = setTimeout(function () { toast.classList.remove("show"); }, 2200);
  }
  function add(key) {
    if (!C.items[key]) return;
    var x = cart.filter(function (i) { return i.k === key; })[0];
    if (x) x.q = Math.min(10, x.q + 1); else cart.push({ k: key, q: 1 });
    save(cart);
    showToast(C.msg.added);
    open();
  }

  // add buttons: product pages ([data-cart-add]) and product cards ([data-cart-key] inside a link)
  document.addEventListener("click", function (e) {
    var b = e.target.closest && e.target.closest("[data-cart-add], .card-buy[data-cart-key]");
    if (b) {
      e.preventDefault(); e.stopPropagation();
      var key = b.getAttribute("data-cart-key");
      if (!key) { var wrap = b.closest("[data-cart-wrap]"); var s = wrap && wrap.querySelector("[data-cart-opt]"); key = s ? s.value : ""; }
      add(key);
      return;
    }
    if (e.target.closest && e.target.closest("[data-cart-open]")) { e.preventDefault(); open(); return; }
    if (e.target.closest && (e.target.closest("[data-cart-close]") || e.target.closest("[data-cart-ov]"))) { e.preventDefault(); close(); }
  }, true);
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && drawer.classList.contains("open")) close();
    var b = e.target.closest && e.target.closest(".card-buy[data-cart-key]");
    if (b && (e.key === "Enter" || e.key === " ")) { e.preventDefault(); e.stopPropagation(); add(b.getAttribute("data-cart-key")); }
  }, true);

  selC.addEventListener("change", function () { try { localStorage.setItem(CKEY, selC.value); } catch (e) {} render(); });

  pay.addEventListener("click", function () {
    var t = totals();
    if (!cart.length || !t.zone || t.tier < 0) { render(); return; }
    pay.disabled = true; pay.classList.add("loading");
    msg.textContent = ""; msg.className = "buy-msg";
    try { localStorage.setItem("karsuki_lang", C.lang); } catch (e) {}
    fetch(C.worker, { method: "POST", headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ action: "checkout", lang: C.lang, country: selC.value,
                             items: cart.map(function (x) { return { key: x.k, qty: x.q }; }) }) })
      .then(function (r) { return r.json().catch(function () { return {}; }); })
      .then(function (d) {
        if (d && d.url) { window.location.href = d.url; return; }
        throw d || {};
      })
      .catch(function (d) {
        pay.disabled = false; pay.classList.remove("loading");
        msg.textContent = d && d.error === "too_heavy" ? C.msg.heavy : C.msg.err;
        msg.className = "buy-msg err";
      });
  });

  // keep several open tabs in sync
  window.addEventListener("storage", function (e) { if (e.key === KEY) { cart = load(); render(); } });

  render();
  if (location.hash === "#cart") setTimeout(open, 200);
  if (location.hash === "#add") {
    setTimeout(function () {
      var w = document.querySelector("[data-cart-wrap]");
      if (w) { w.scrollIntoView({ behavior: "smooth", block: "center" }); w.classList.add("pulse"); var s = w.querySelector("[data-cart-opt]"); if (s) s.focus(); }
    }, 300);
  }
})();
