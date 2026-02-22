from googletrans import Translator

translator = Translator()

def translate_text(text, lang_code):
    translated = translator.translate(text, dest=lang_code)
    return translated.text