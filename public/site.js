(function () {
  var C = window.SITE_CONFIG || {};

  var toggle = document.querySelector(".nav-toggle");
  var nav = document.getElementById("site-nav");
  if (toggle && nav) {
    toggle.addEventListener("click", function () {
      var open = nav.classList.toggle("open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
  }

  document.querySelectorAll("[data-year]").forEach(function (el) {
    el.textContent = new Date().getFullYear();
  });

  if (C.licenseNumber) {
    document.querySelectorAll("[data-license]").forEach(function (el) {
      el.textContent = "Florida real estate license " + C.licenseNumber;
      el.hidden = false;
    });
  }

  var reviewSection = document.getElementById("reviews-section");
  var reviewList = document.getElementById("reviews");
  if (reviewSection && reviewList && Array.isArray(C.reviews) && C.reviews.length) {
    C.reviews.forEach(function (r) {
      var fig = document.createElement("figure");
      fig.className = "review";
      var bq = document.createElement("blockquote");
      bq.textContent = r.quote || "";
      var cap = document.createElement("figcaption");
      cap.textContent = [r.name, r.detail].filter(Boolean).join(", ");
      fig.appendChild(bq);
      fig.appendChild(cap);
      reviewList.appendChild(fig);
    });
    if (C.googleReviewsUrl) {
      var link = document.getElementById("reviews-link");
      if (link) {
        link.href = C.googleReviewsUrl;
        link.hidden = false;
      }
    }
    reviewSection.hidden = false;
  }

  function showMessage(form, text, kind) {
    var msg = form.querySelector(".form-msg");
    if (!msg) return;
    msg.textContent = text;
    msg.className = "form-msg " + kind;
  }

  document.querySelectorAll("form[data-lead-form]").forEach(function (form) {
    var button = form.querySelector("button[type=submit]");
    var label = button ? button.textContent : "";

    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if (!form.reportValidity()) return;

      var data = new FormData(form);
      var first = String(data.get("name") || "").split(" ")[0];

      if (data.get("company_website")) {
        showMessage(form, "Thanks. I'll be in touch soon.", "ok");
        return;
      }

      var phoneInput = form.querySelector("input[name=phone]");
      if (phoneInput) {
        var digits = String(phoneInput.value || "").replace(/\D/g, "");
        if (digits.length === 11 && digits.charAt(0) === "1") digits = digits.slice(1);
        if (!/^[2-9]\d{9}$/.test(digits)) {
          showMessage(form, "Please enter a 10-digit phone number, like 805-824-2641, so I can reach you.", "err");
          phoneInput.focus();
          return;
        }
      }

      data.append("page", location.pathname);
      data.append("submitted_at", new Date().toISOString());
      data.append("source", "DJ Brooks realtor website");

      if (C.formEndpoint) {
        button.disabled = true;
        button.textContent = "Sending...";
        fetch(C.formEndpoint, { method: "POST", body: new URLSearchParams(data), mode: "no-cors" })
          .then(function () {
            form.reset();
            button.disabled = false;
            button.textContent = label;
            showMessage(form, "Thanks" + (first ? ", " + first : "") + ". I got your message and will reach out as soon as I can. If it's urgent, call or text 805-824-2641.", "ok");
          })
          .catch(function () {
            button.disabled = false;
            button.textContent = label;
            showMessage(form, "That didn't go through. Please call or text 805-824-2641 or email " + (C.email || "dj@outfastrealty.com") + ".", "err");
          });
        return;
      }

      var lines = [];
      data.forEach(function (value, key) {
        if (["company_website", "consent", "page", "submitted_at", "source"].indexOf(key) === -1 && value) {
          lines.push(key.replace(/_/g, " ") + ": " + value);
        }
      });
      var subject = "Website inquiry from " + (data.get("name") || "a visitor");
      window.location.href = "mailto:" + (C.email || "dj@outfastrealty.com") +
        "?subject=" + encodeURIComponent(subject) +
        "&body=" + encodeURIComponent(lines.join("\n"));
      showMessage(form, "Your email app should open with your message ready to send. You can also call or text 805-824-2641.", "ok");
    });
  });
})();
