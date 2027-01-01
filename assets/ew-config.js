/* =====================================================================
   EVERWARD TOURS — platform client configuration
   ---------------------------------------------------------------------
   Loaded by register.html, login.html and email-confirmed.html before
   assets/ew-auth.js. Mirrors the shared-config pattern used by the
   other Solomon Kin platform sites (Cast AI Stars' cas-config.js,
   HarborLink's hlp-config.js).

   SUPABASE_ANON_KEY is the solomon-kin-platform project's ANON /
   publishable key. That key is designed to be public: it ships in every
   browser, and all data access behind it is governed by the platform's
   row-level security. NEVER put a service_role key in this file.

   Source of this key: the platform project's own published client
   configs (castaistars-site/assets/cas-config.js,
   harborlink-overhaul site/assets/hlp-config.js), project
   "solomon-kin-platform" (ref vdppesvpnhoqxfjniplf).
   ===================================================================== */
window.EW_CONFIG = {
  SUPABASE_URL: "https://vdppesvpnhoqxfjniplf.supabase.co",
  SUPABASE_ANON_KEY: "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InZkcHBlc3ZwbmhvcXhmam5pcGxmIiwicm9sZSI6ImFub24iLCJpYXQiOjE3OTg0MDYzODksImV4cCI6MjExMzk4MjM4OX0.Y991fJiBb8MqFxUVAiCTG-iS_AEkRZOoEG62BBVDKqU",

  /* This site's domain identity. Passed as app_domain in the sign-up
     user metadata so the platform's confirmation-email system brands
     the confirmation email for everwardtours.com. */
  APP_DOMAIN: "everwardtours.com",

  /* Where the confirmation-email link returns the new account holder.
     DEPENDENCY: this URL must be added to the platform project's
     redirect allowlist (Supabase → Authentication → URL Configuration)
     alongside https://everwardtours.com/** — flagged in the build
     report for the platform pass. */
  EMAIL_CONFIRM_URL: "https://everwardtours.com/email-confirmed.html"
};
