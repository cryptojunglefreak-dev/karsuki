/* KARSUKI shop: Add-to-cart buttons + cart on karsuki.com, checkout on Shopify.
   Config comes from window.KARSUKI_SHOP (written by site-src/build.py).
   Without a domain/token this file does nothing and the site keeps its
   "Enquire" buttons. */
(function () {
  var C = window.KARSUKI_SHOP;
  if (!C || !C.domain || !C.token) return;
  var S = C.text || {};
  var RED = "#d30000", RED_D = "#a80000";
  var FONT = "Oswald, Helvetica, Arial, sans-serif";
  var SRC = "https://sdks.shopifycdn.com/buy-button/latest/buy-button-storefront.min.js";

  var btn = {
    "font-family": FONT, "font-size": "15px", "font-weight": "500",
    "letter-spacing": "0.12em", "text-transform": "uppercase",
    "padding-top": "17px", "padding-bottom": "17px", "padding-left": "34px", "padding-right": "34px",
    "background-color": RED, "border-radius": "0",
    ":hover": { "background-color": RED_D }, ":focus": { "background-color": RED_D }
  };

  var OPTIONS = {
    product: {
      iframe: true,
      googleFonts: ["Oswald"],
      contents: { img: false, title: false, price: false, description: false, options: true, quantity: false, button: true },
      text: { button: S.add || "Add to cart", outOfStock: S.add || "Add to cart" },
      styles: {
        product: { "text-align": "left", "max-width": "100%", "margin-left": "0", "margin-bottom": "0" },
        button: btn
      }
    },
    option: {
      styles: {
        label: { "font-family": FONT, "color": "#bdbdbd", "letter-spacing": "0.1em", "text-transform": "uppercase", "font-size": "12px" },
        select: { "font-family": FONT, "color": "#ffffff", "background-color": "#141414", "border-color": "#3a3a3a", "border-radius": "0", "font-size": "15px" },
        "select:focus": { "border-color": RED }
      }
    },
    cart: {
      popup: false,
      googleFonts: ["Oswald"],
      text: {
        title: S.cartTitle || "Cart", total: S.total || "Subtotal", button: S.checkout || "Checkout",
        empty: S.empty || "Your cart is empty.", notice: S.notice || ""
      },
      contents: { note: false },
      styles: {
        button: btn,
        title: { "font-family": FONT, "text-transform": "uppercase", "letter-spacing": "0.1em" }
      }
    },
    toggle: {
      googleFonts: ["Oswald"],
      styles: {
        toggle: { "background-color": RED, ":hover": { "background-color": RED_D }, ":focus": { "background-color": RED_D } },
        count: { "font-family": FONT, "font-size": "15px" }
      }
    },
    lineItem: { styles: { title: { "font-family": FONT } } }
  };
  var MONEY = "%E2%82%AC%7B%7Bamount%7D%7D"; // €{{amount}}

  function start() {
    var client = ShopifyBuy.buildClient({ domain: C.domain, storefrontAccessToken: C.token, language: C.lang || "en" });
    ShopifyBuy.UI.onReady(client).then(function (ui) {
      var nodes = document.querySelectorAll("[data-shop-handle]");
      if (nodes.length) {
        nodes.forEach(function (el) {
          ui.createComponent("product", { handle: el.getAttribute("data-shop-handle"), node: el, moneyFormat: MONEY, options: OPTIONS });
          el.closest(".pp-buy-wrap") && el.closest(".pp-buy-wrap").classList.add("is-live");
        });
      } else {
        ui.createComponent("cart", { moneyFormat: MONEY, options: OPTIONS });
      }
    });
  }

  if (window.ShopifyBuy && window.ShopifyBuy.UI) { start(); return; }
  var s = document.createElement("script");
  s.async = true; s.src = SRC; s.onload = start;
  (document.head || document.body).appendChild(s);
})();
