/* Site settings. Change these in one place. The Supabase key below is the public "publishable" key:
   it can only INSERT new leads (row-level security blocks reading), so it is safe in the browser. */
window.NRIF_CONFIG = {
  brand: "The NRI Foundation",
  phoneDisplay: "+91 78900 00890",
  whatsapp: "917890000890",
  supabaseUrl: "https://wgleiobzdkkckkpucvbm.supabase.co",
  waGate: false, // true = ask name + phone before opening WhatsApp (test of direct chat started 20 Dec 2026)
  supabaseKey: "sb_publishable_c5gW3MoluG8Ia_BP55eJBA_j-w-QrLn"
};
