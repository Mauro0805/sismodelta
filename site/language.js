const languageButton = document.getElementById("language");
const navigation = document.getElementById("site-nav");
const english = document.getElementById("english");
const portuguese = document.getElementById("portugues");

languageButton.addEventListener("click", () => {
  const showPortuguese = portuguese.hidden;
  english.hidden = showPortuguese;
  portuguese.hidden = !showPortuguese;
  document.documentElement.lang = showPortuguese ? "pt-BR" : "en";
  document.title = showPortuguese
    ? "SismoDelta | Boletim de terremotos"
    : "SismoDelta | Earthquake change bulletin";
  navigation.setAttribute("aria-label", showPortuguese ? "Idiomas e código" : "Languages and code");
  languageButton.textContent = showPortuguese ? "English" : "Português";
  languageButton.lang = showPortuguese ? "en" : "pt-BR";
});

languageButton.hidden = false;
