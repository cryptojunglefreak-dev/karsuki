/* KARSUKI order form (product pages).
   With a Web3Forms access key (data-key) the order is emailed to KARSUKI.
   Without a key the customer's email app opens with the order filled in. */
(function () {
  var forms = document.querySelectorAll("[data-order-form]");
  if (!forms.length) return;

  forms.forEach(function (f) {
    var co = f.querySelectorAll(".of-co");
    var msg = f.querySelector(".of-msg");
    var btn = f.querySelector("button[type=submit]");

    function syncBuyer() {
      var r = f.querySelector("input[name=Buyer]:checked");
      var isCo = r && r.value === "Company";
      co.forEach(function (el) {
        el.hidden = !isCo;
        var i = el.querySelector("input");
        if (i) i.required = isCo && i.name === "Company";
      });
    }
    f.querySelectorAll("input[name=Buyer]").forEach(function (r) { r.addEventListener("change", syncBuyer); });
    syncBuyer();

    function show(kind) {
      msg.textContent = msg.getAttribute("data-" + kind) || "";
      msg.className = "of-msg " + (kind === "err" ? "err" : "ok");
    }

    f.addEventListener("submit", function (e) {
      e.preventDefault();
      if (!f.checkValidity()) { f.reportValidity(); return; }
      var hp = f.querySelector("[name=botcheck]");
      if (hp && hp.checked) return;

      var data = {};
      new FormData(f).forEach(function (v, k) { if (k !== "botcheck" && v !== "") data[k] = v; });
      var subject = "New order: " + data.Product + " / " + (data.Option || "") + " x" + (data.Quantity || 1) +
                    " / " + (data.Country || "");
      var key = f.getAttribute("data-key");

      if (!key) {
        var body = Object.keys(data).map(function (k) { return k + ": " + data[k]; }).join("\n");
        window.location.href = "mailto:" + f.getAttribute("data-to") +
          "?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(body);
        show("mail");
        return;
      }

      var label = btn.textContent;
      btn.disabled = true;
      btn.textContent = btn.getAttribute("data-sending") || label;
      data.access_key = key;
      data.subject = subject;
      data.from_name = "KARSUKI website";
      fetch("https://api.web3forms.com/submit", {
        method: "POST",
        headers: { "Content-Type": "application/json", "Accept": "application/json" },
        body: JSON.stringify(data)
      })
        .then(function (r) { return r.json(); })
        .then(function (j) {
          if (!j || !j.success) throw new Error("send failed");
          show("ok");
          f.reset();
          syncBuyer();
        })
        .catch(function () { show("err"); })
        .then(function () { btn.disabled = false; btn.textContent = label; });
    });
  });
})();
