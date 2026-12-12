/*
  Settings you can change without touching the page files.
  Tell Claude what to change and it will update this file, or edit it yourself.
*/
window.SITE_CONFIG = {
  // Where the lead forms send their data (REsimpli webhook, Zapier hook, or form service URL).
  // Leave empty until you have it. While empty, the form opens an email to you instead.
  formEndpoint: "https://hooks.zapier.com/hooks/catch/22606607/C02o2w9zWZJdIfES8/",

  // Where the fallback email goes.
  email: "dj@outfastrealty.com",

  // Shown in the footer when filled in, for example "SL1234567".
  licenseNumber: "SL3549473",

  // Link to your Google reviews page once your Google Business Profile is live.
  googleReviewsUrl: "",

  // Add real client reviews here. The reviews section stays hidden while this list is empty.
  // Example:
  // { quote: "DJ made selling our house simple.", name: "First name L.", detail: "Sold in Riverview" }
  reviews: []
};
