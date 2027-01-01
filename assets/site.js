/* =====================================================================
   EVERWARD TOURS — site behaviour + partner handoff engine
   ---------------------------------------------------------------------
   BOOKING MODEL (honest by design): EverWard curates, protects and
   supports the journey; the booking itself is completed with the
   travel partner named on each button. Partner links carry EverWard's
   affiliate tracking IDs once the programs below are approved — until
   then the same links run untracked and no commission is earned.

   WHERE EACH ID LANDS AFTER APPROVAL:
   - booking.aid        Booking.com via CJ (aid parameter)
   - expedia.affcid     Expedia Group Affiliate Programme (affcid)
   - viator.pid         Viator direct partner ID (pid + mcid)
   - gyg.partnerId      GetYourGuide direct (partner_id)
   - discoverCars.aid   Discover Cars direct (a_aid)
   - airalo.ref         Airalo via Impact (ircid handled by Impact)
   - safetywing.ref     SafetyWing ambassador reference
   - travelpayouts.marker  Travelpayouts marker (routes via tp links)
   ===================================================================== */
window.EW_PARTNERS = {
  booking:      { aid: "" },
  expedia:      { affcid: "" },
  viator:       { pid: "", mcid: "everward" },
  gyg:          { partnerId: "" },
  discoverCars: { aid: "" },
  airalo:       { ref: "" },
  safetywing:   { ref: "" },
  travelpayouts:{ marker: "" }
};

(function () {
  "use strict";
  var P = window.EW_PARTNERS;
  var enc = encodeURIComponent;

  function qs(params) {
    var parts = [];
    Object.keys(params).forEach(function (k) {
      if (params[k]) parts.push(enc(k) + "=" + enc(params[k]));
    });
    return parts.length ? "?" + parts.join("&") : "";
  }

  /* ---- partner URL builders (stable public routes) ---- */
  var builders = {
    stays: function (s) {
      var u = "https://www.booking.com/searchresults.html" + qs({
        ss: s.dest, checkin: s.inDate, checkout: s.outDate,
        group_adults: s.adults || "2", no_rooms: s.rooms || "1",
        aid: P.booking.aid, label: "everwardtours"
      });
      return u;
    },
    staysAlt: function (s) {
      return "https://www.expedia.com/Hotel-Search" + qs({
        destination: s.dest, startDate: s.inDate, endDate: s.outDate,
        adults: s.adults || "2", affcid: P.expedia.affcid
      });
    },
    flights: function (s) {
      var from = (s.from || "").trim(), to = (s.to || "").trim();
      if (/^[A-Za-z]{3}$/.test(from) && /^[A-Za-z]{3}$/.test(to)) {
        var d = (s.inDate || "").replace(/-/g, "").slice(2); // yymmdd
        return "https://www.skyscanner.com/transport/flights/" +
          from.toLowerCase() + "/" + to.toLowerCase() + (d ? "/" + d : "") + "/" +
          qs({ adults: s.adults || "1" });
      }
      return "https://www.skyscanner.com/";
    },
    tours: function (s) {
      return "https://www.viator.com/searchResults/all/ALL" + qs({
        q: s.dest, pid: P.viator.pid, mcid: P.viator.mcid
      });
    },
    toursAlt: function (s) {
      return "https://www.getyourguide.com/s/" + qs({
        q: s.dest, partner_id: P.gyg.partnerId
      });
    },
    cars: function (s) {
      return "https://www.discovercars.com/" + qs({ a_aid: P.discoverCars.aid });
    },
    esim: function () { return "https://www.airalo.com/"; },
    insurance: function () { return "https://safetywing.com/nomad-insurance/"; },
    events: function (s) {
      return "https://www.getyourguide.com/s/" + qs({
        q: s.dest, partner_id: P.gyg.partnerId
      });
    }
  };
  window.EW_BUILD = builders;

  function partnerAttrs(a) {
    a.setAttribute("target", "_blank");
    a.setAttribute("rel", "sponsored noopener");
  }

  /* ---- mobile nav ---- */
  var toggle = document.querySelector(".nav-toggle");
  var nav = document.querySelector(".main-nav");
  if (toggle && nav) {
    toggle.addEventListener("click", function () {
      var open = nav.classList.toggle("open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
  }

  /* ---- search tabs + submit → results.html ---- */
  var tabs = document.querySelectorAll(".search-tabs button");
  var activeType = "stays";
  tabs.forEach(function (b) {
    b.addEventListener("click", function () {
      tabs.forEach(function (x) { x.classList.remove("active"); });
      b.classList.add("active");
      activeType = b.getAttribute("data-type") || "stays";
      var destLabel = document.querySelector("[data-dest-label]");
      if (destLabel) {
        destLabel.textContent = {
          stays: "Destination", flights: "Where to?", cars: "Pick-up location",
          tours: "Destination", cruises: "Departure port or region",
          events: "City", esims: "Destination country", insurance: "Home country"
        }[activeType] || "Destination";
      }
    });
  });
  var searchForm = document.getElementById("ew-search");
  if (searchForm) {
    searchForm.addEventListener("submit", function (e) {
      e.preventDefault();
      var v = function (id) {
        var el = document.getElementById(id);
        return el ? el.value.trim() : "";
      };
      var url = "results.html" + qs({
        type: activeType, dest: v("f-dest"), from: v("f-from"),
        in: v("f-in"), out: v("f-out"), guests: v("f-guests")
      });
      window.location.href = url;
    });
  }

  /* ---- results page hydration ---- */
  if (document.body.getAttribute("data-page") === "results") {
    var q = new URLSearchParams(window.location.search);
    var dest = q.get("dest") || "Paris";
    var type = q.get("type") || "stays";
    var typeNames = { stays: "Stays", flights: "Flights", cars: "Cars", tours: "Tours & activities",
      cruises: "Cruises", events: "Events & tickets", esims: "eSIMs", insurance: "Travel insurance" };
    var h = document.getElementById("results-title");
    if (h) h.textContent = (typeNames[type] || "Stays") + " in " + dest;
    var sub = document.getElementById("results-sub");
    if (sub) sub.textContent = "Curated by the EverWard desk for " + dest +
      " — live availability and final pricing are confirmed with our booking partner.";
    var search = { dest: dest, from: q.get("from") || "", inDate: q.get("in") || "",
      outDate: q.get("out") || "", adults: (q.get("guests") || "2").replace(/\D/g, "") || "2", rooms: "1" };
    var builder = builders[type] || builders.stays;
    document.querySelectorAll("[data-partner-cta]").forEach(function (a) {
      var kind = a.getAttribute("data-partner-cta");
      var fn = builders[kind] || builder;
      a.href = fn(search); partnerAttrs(a);
    });
    /* filters */
    var cards = Array.prototype.slice.call(document.querySelectorAll("[data-tags]"));
    document.querySelectorAll(".filters input[type=checkbox]").forEach(function (cb) {
      cb.addEventListener("change", function () {
        var active = [];
        document.querySelectorAll(".filters input[type=checkbox]:checked").forEach(function (c) {
          active.push(c.value);
        });
        cards.forEach(function (card) {
          var tags = (card.getAttribute("data-tags") || "").split(" ");
          var show = active.every(function (t) { return tags.indexOf(t) !== -1; });
          card.style.display = show ? "" : "none";
        });
      });
    });
    /* sort */
    var sortSel = document.getElementById("sort-by");
    var list = document.getElementById("results-list");
    if (sortSel && list) {
      sortSel.addEventListener("change", function () {
        var mode = sortSel.value;
        var items = Array.prototype.slice.call(list.querySelectorAll("[data-score]"));
        items.sort(function (a, b) {
          if (mode === "score") return parseFloat(b.getAttribute("data-score")) - parseFloat(a.getAttribute("data-score"));
          if (mode === "name") return a.getAttribute("data-name").localeCompare(b.getAttribute("data-name"));
          return 0;
        });
        items.forEach(function (it) { list.appendChild(it); });
      });
    }
  }

  /* ---- generic partner links anywhere on the site ---- */
  document.querySelectorAll("[data-partner]").forEach(function (a) {
    var kind = a.getAttribute("data-partner");
    var dest = a.getAttribute("data-dest") || "";
    var fn = builders[kind];
    if (fn) { a.href = fn({ dest: dest, adults: "2", rooms: "1" }); partnerAttrs(a); }
  });

  /* ---- booking widget → checkout ---- */
  var widget = document.getElementById("booking-widget-form");
  if (widget) {
    widget.addEventListener("submit", function (e) {
      e.preventDefault();
      var v = function (id) { var el = document.getElementById(id); return el ? el.value : ""; };
      window.location.href = "checkout.html" + qs({
        stay: widget.getAttribute("data-stay") || "Showcase stay",
        in: v("bw-in"), out: v("bw-out"), guests: v("bw-guests"), room: v("bw-room")
      });
    });
  }

  /* ---- checkout handoff ---- */
  if (document.body.getAttribute("data-page") === "checkout") {
    var q2 = new URLSearchParams(window.location.search);
    var stayName = document.getElementById("co-stay");
    if (stayName && q2.get("stay")) stayName.textContent = q2.get("stay");
    var meta = document.getElementById("co-meta");
    if (meta) {
      var bits = [];
      if (q2.get("in")) bits.push("Check-in " + q2.get("in"));
      if (q2.get("out")) bits.push("Check-out " + q2.get("out"));
      if (q2.get("guests")) bits.push(q2.get("guests") + " guest(s)");
      if (q2.get("room")) bits.push(q2.get("room"));
      meta.textContent = bits.join(" · ") || "Dates and party size carried from your search.";
    }
    var hand = document.getElementById("co-handoff");
    if (hand) {
      hand.href = builders.stays({ dest: q2.get("stay") || "Paris", inDate: q2.get("in") || "",
        outDate: q2.get("out") || "", adults: "2", rooms: "1" });
      partnerAttrs(hand);
    }
  }

  /* ---- mailto-composed request forms (concierge, charter, partners) ---- */
  document.querySelectorAll("form[data-mailto]").forEach(function (form) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var to = form.getAttribute("data-mailto");
      var subject = form.getAttribute("data-subject") || "EverWard request";
      var lines = [subject, ""];
      form.querySelectorAll("input, select, textarea").forEach(function (el) {
        if (!el.name || el.type === "submit") return;
        lines.push(el.name + ": " + el.value);
      });
      lines.push("", "Sent from everwardtours.com");
      window.location.href = "mailto:" + to + "?subject=" + enc(subject) +
        "&body=" + enc(lines.join("\n"));
      var msg = form.querySelector(".form-msg");
      if (msg) {
        msg.className = "form-msg show ok";
        msg.textContent = "Your email app should now open with the request composed — just press send and the EverWard desk will reply. If nothing opened, write to us at " + to + ".";
      }
    });
  });

  /* ---- newsletter (Circle) ---- */
  document.querySelectorAll("form[data-newsletter]").forEach(function (form) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var msg = form.querySelector(".form-msg");
      if (msg) {
        msg.className = "form-msg show ok";
        msg.innerHTML = "Welcome to the Circle list. Create your free EverWard account to complete your membership — <a href=\"register.html\">join EverWard Circle</a>.";
      }
      form.reset();
    });
  });

  /* ---- header session state ---- */
  if (window.EW_AUTH && window.EW_AUTH.ready()) {
    window.EW_AUTH.getSession().then(function (session) {
      if (!session) return;
      document.querySelectorAll("[data-signin-link]").forEach(function (a) {
        a.textContent = "My EverWard";
        a.setAttribute("href", "profile.html");
      });
    });
  }

  /* ---- footer year ---- */
  document.querySelectorAll("[data-year]").forEach(function (el) {
    el.textContent = new Date().getFullYear();
  });
})();
