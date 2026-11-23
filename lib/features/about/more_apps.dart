/// Related HomiLabs apps on the About screen. Names are store titles, so they are not translated.
const moreApps = [
  (name: 'TOEFL iBT Prep: Mock Tests', package: 'com.homilabs.toefl_prep'),
  (name: 'GRE Prep: Mock Tests & Vocab', package: 'com.homilabs.gre_prep'),
  (name: 'PLAB 1 Simulator: UK Mocks', package: 'com.homilabs.plab1prep'),
  (name: 'Lingo15: Learn A Language', package: 'com.homilabs.lingo15'),
];

/// A Play link tagged so Play Console reports installs that came from this app.
String playLink(String package) =>
    'https://play.google.com/store/apps/details?id=$package'
    '&referrer=utm_source%3Dielts_simulator%26utm_medium%3Dapp%26utm_campaign%3Dcrosspromo';
