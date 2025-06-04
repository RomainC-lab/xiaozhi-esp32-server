// main/manager-web/src/utils/constant.js
import i18n from '../i18n'; // Adjust path if necessary

const HAVE_NO_RESULT_KEY = 'common.noResult'; // Use a key

export default {
    // Define HAVE_NO_RESULT as a getter to ensure it uses the current locale
    get HAVE_NO_RESULT() {
        return i18n.t(HAVE_NO_RESULT_KEY);
    },
    PAGE: {
        LOGIN: '/login',
    },
    STORAGE_KEY: {
        TOKEN: 'TOKEN',
        PUBLIC_KEY: 'PUBLIC_KEY',
        USER_TYPE: 'USER_TYPE'
    },
    Lang: {
        'zh_cn': 'zh_cn', 'zh_tw': 'zh_tw', 'en': 'en'
    },
    FONT_SIZE: {
        'big': 'big',
        'normal': 'normal',
    },
    get(map, key) {
        // If the map is intended to be localized, this 'get' function might need adjustment
        // For now, assume it's used for non-localized maps.
        // If map[key] is undefined, it will return the localized HAVE_NO_RESULT
        return map[key] || i18n.t(HAVE_NO_RESULT_KEY);
    }
}
