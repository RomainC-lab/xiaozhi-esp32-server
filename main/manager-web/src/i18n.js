import Vue from 'vue';
import VueI18n from 'vue-i18n';
import ElementLocale from 'element-ui/lib/locale';
import enLocale from 'element-ui/lib/locale/lang/en';
import zhLocale from 'element-ui/lib/locale/lang/zh-CN';
import frLocale from 'element-ui/lib/locale/lang/fr'; // Element UI French locale

import customZhCnMessages from './locales/zh-CN.json';
import customFrFrMessages from './locales/fr-FR.json';

Vue.use(VueI18n);

const messages = {
  'zh-CN': {
    ...customZhCnMessages,
    ...zhLocale // Element UI Chinese messages
  },
  'fr-FR': {
    ...customFrFrMessages,
    ...frLocale // Element UI French messages
  }
};

// Function to get browser language or default
const getInitialLocale = () => {
  const browserLang = navigator.language || navigator.userLanguage;
  if (browserLang.startsWith('fr')) {
    return 'fr-FR';
  }
  if (browserLang.startsWith('zh')) {
    return 'zh-CN';
  }
  return 'zh-CN'; // Default language
};

const i18n = new VueI18n({
  locale: getInitialLocale(), // Set locale
  fallbackLocale: 'zh-CN', // Set fallback locale
  messages, // Set locale messages
});

// This is important for ElementUI to work with VueI18n
ElementLocale.i18n((key, value) => i18n.t(key, value));

export default i18n;
