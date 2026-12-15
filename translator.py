from deep_translator import MyMemoryTranslator
from deep_translator.exceptions import (
    LanguageNotSupportedException,
    TranslationNotFound,
    RequestError
)


def translate_text(text, source_language, target_language):

    # 1. Validate input
    if not text or not text.strip():
        return "Please enter some text."

    # 2. Check source and target languages
    if source_language == target_language:
        return "Source and target languages cannot be the same."

    try:
        # 3. Create translator object
        translator = MyMemoryTranslator(
            source=source_language,
            target=target_language
        )

        # 4. Perform translation
        result = translator.translate(text.strip())

        # 5. Validate translation result
        if not result:
            return "Translation Error: No translation result received."

        return result

    except LanguageNotSupportedException:
        return "Translation Error: Selected language is not supported."

    except TranslationNotFound:
        return "Translation Error: Translation could not be found."

    except RequestError:
        return "Translation Error: Unable to connect to translation server. Check your internet connection."

    except Exception as e:
        return f"Translation Error: Something went wrong. Details: {e}"