# main/xiaozhi-server/core/i18n.py
import importlib
from config.config_loader import load_config

_translations = {}
_current_language = None

def load_translations():
    global _translations, _current_language
    config = load_config()
    language = config.get("language", "zh_CN").lower() # Default to zh_CN if not set

    if _current_language == language and _translations:
        return

    _current_language = language
    try:
        # Ensure module path is correct if your locales are in a sub-package
        # e.g., if locales is directly under main/xiaozhi-server: from locales import language_module
        module_name = f"locales.{language}"
        lang_module = importlib.import_module(module_name)
        _translations = lang_module.translations
        print(f"Successfully loaded translations for {language}")
    except ImportError:
        print(f"Warning: Could not load translation file for language '{language}'. Falling back to Chinese (zh_cn).")
        try:
            # Fallback to Chinese
            from locales import zh_cn
            _translations = zh_cn.translations
            _current_language = "zh_cn" # Explicitly set fallback language
        except ImportError:
            print("Error: Could not load fallback Chinese (zh_cn) translations.")
            _translations = {} # No translations available
            _current_language = None


def get_text(key, **kwargs):
    if not _translations: # Ensure translations are loaded if not already
        load_translations()

    # Attempt to get the translation
    translated_text = _translations.get(key)

    if translated_text is None:
        print(f"Warning: Translation key '{key}' not found for language '{_current_language}'. Returning key itself.")
        # Fallback for missing keys: return the key itself or a default message
        return key

    try:
        return translated_text.format(**kwargs)
    except KeyError as e:
        print(f"Warning: Missing placeholder {e} in translation for key '{key}' in language '{_current_language}'.")
        return translated_text # Return the untemplated string

# Initial load
load_translations()

# Example usage (for testing, can be removed)
# if __name__ == '__main__':
#     print(get_text("HELLO_WORLD"))
#     print(get_text("WEATHER_LOCATION_NOT_FOUND", location="Paris"))
#     # To test French, you would need to change config.yaml language to "fr_FR"
