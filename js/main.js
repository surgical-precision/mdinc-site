{
  // Contact form. Works with no server: it opens the visitor's email app with the request filled in.
  // Optional: paste a form-service endpoint (for example Formspree) below to receive requests without email apps.
  const FORM_ENDPOINT = "";
  const TO = "contact@mdinc.icu";
  const form = document.getElementById("booking-form");
  const status = document.getElementById("form-status");
  if (form) {
    // Preselect a treatment when arriving from the store or treatments page (contact.html?service=hydration)
    const pick = new URLSearchParams(location.search).get("service");
    if (pick && form.service.querySelector(`option[value="${CSS.escape(pick)}"]`)) form.service.value = pick;
    form.addEventListener("submit", async e => {
      e.preventDefault();
      if (form.website.value) return; // spam trap
      const d = Object.fromEntries(new FormData(form));
      const body = `Name: ${d.name}\nEmail: ${d.email}\nPhone: ${d.phone || "-"}\nService: ${d.service}\nLocation: ${d.location || "-"}\nPreferred date: ${d.date || "-"}\n\n${d.message || ""}`;
      if (FORM_ENDPOINT) {
        try {
          const r = await fetch(FORM_ENDPOINT, {method: "POST", headers: {"Accept": "application/json"}, body: new FormData(form)});
          if (!r.ok) throw new Error(r.status);
          status.textContent = "Thanks, your request was received. We will reply by email.";
          form.reset();
          return;
        } catch (err) { /* fall back to email below */ }
      }
      location.href = `mailto:${TO}?subject=${encodeURIComponent("Booking request: " + d.service)}&body=${encodeURIComponent(body)}`;
      status.textContent = `Your email app should open with your request. If it doesn't, email us at ${TO}.`;
    });
  }
  const y = document.getElementById("year");
  if (y) y.textContent = new Date().getFullYear();
}
