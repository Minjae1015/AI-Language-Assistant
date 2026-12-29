# Imports
import json
import os
import urllib.error
import urllib.parse
import urllib.request
import spacy

# Languages
languages = {
    "1": "Korean",
    "2": "English",
    "3": "Japanese",
    "4": "Chinese (Simplified)",
    "5": "French",
    "6": "German",
    "7": "Spanish",
}

lang_codes = {
    "Korean": "ko",
    "English": "en",
    "Japanese": "ja",
    "Chinese (Simplified)": "zh-CN",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
}

# DeepL codes
deepl_source = {
    "ko": "KO",
    "en": "EN",
    "ja": "JA",
    "zh-CN": "ZH",
    "fr": "FR",
    "de": "DE",
    "es": "ES",
}

deepl_target = {
    "ko": "KO",
    "en": "EN-US",
    "ja": "JA",
    "zh-CN": "ZH-HANS",
    "fr": "FR",
    "de": "DE",
    "es": "ES",
}

DEEPL_KEY = os.environ.get("DEEPL_KEY")
GROQ_API_KEY = os.environ.get("GROQ_API_KEY")
GROQ_MODEL = os.environ.get("GROQ_MODEL", "openai/gpt-oss-20b")

# File paths
base_dir = os.path.dirname(os.path.abspath(__file__))
input_file = os.path.join(base_dir, "input.txt")
history_file = os.path.join(base_dir, "history.txt")
history = []

# spaCy models
spacy_models = {
    "ko": "ko_core_news_sm",
    "en": "en_core_web_sm",
    "ja": "ja_core_news_sm",
    "zh-CN": "zh_core_web_sm",
    "fr": "fr_core_news_sm",
    "de": "de_core_news_sm",
    "es": "es_core_news_sm",
}

_loaded_nlp = {}  # Cache loaded spaCy models so they aren't reloaded repeatedly


def get_nlp_model(lang_code):
    if lang_code in _loaded_nlp:
        return _loaded_nlp[lang_code]

    model_name = spacy_models.get(lang_code, "en_core_web_sm")
    try:
        nlp = spacy.load(model_name)
    except OSError:
        print(
            f"Warning: spaCy model '{model_name}' not installed. "
            "Falling back to 'en_core_web_sm'."
        )
        if "en_core_web_sm" not in _loaded_nlp:
            _loaded_nlp["en_core_web_sm"] = spacy.load("en_core_web_sm")
        nlp = _loaded_nlp["en_core_web_sm"]

    _loaded_nlp[lang_code] = nlp
    return nlp


def translate_text(text, source, target):
    if not DEEPL_KEY:
        raise RuntimeError("DEEPL_KEY is not set")

    data = urllib.parse.urlencode(
        {
            "text": text,
            "source_lang": deepl_source[source],
            "target_lang": deepl_target[target],
        }
    ).encode("utf-8")

    req = urllib.request.Request(
        "https://api-free.deepl.com/v2/translate",
        data=data,
        headers={"Authorization": "DeepL-Auth-Key " + DEEPL_KEY},
    )

    with urllib.request.urlopen(req, timeout=30) as response:
        result = json.loads(response.read().decode("utf-8"))

    return result["translations"][0]["text"]


def groq_chat(
    prompt,
    system_prompt="You are a concise, helpful language assistant.",
    model=GROQ_MODEL,
):
    if not GROQ_API_KEY:
        raise RuntimeError("GROQ_API_KEY is not set")

    payload = json.dumps(
        {
            "model": model,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": prompt},
            ],
        }
    ).encode("utf-8")

    req = urllib.request.Request(
        "https://api.groq.com/openai/v1/chat/completions",
        data=payload,
        headers={
            "Authorization": f"Bearer {GROQ_API_KEY}",
            "Content-Type": "application/json",
            "User-Agent": "AI-Language-Assistant/1.0",
        },
    )

    # GROQ error
    try:
        with urllib.request.urlopen(req, timeout=30) as response:
            result = json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as http_err:
        body = ""
        try:
            body = http_err.read().decode("utf-8", errors="replace").strip()
        except Exception:
            pass
        detail = f"{http_err.code} {http_err.reason}"
        if body:
            detail = f"{detail} - {body[:250]}"
        raise RuntimeError(detail) from http_err

    return result["choices"][0]["message"]["content"].strip()


def summarize_with_groq(text, language_name):
    prompt = f"Summarize the following text concisely in {language_name}:\n\n{text}"
    return groq_chat(
        prompt,
        system_prompt="Provide accurate, concise summaries without extra commentary.",
    )


def analyze_sentence(sentence, lang_code="en"):
    nlp = get_nlp_model(lang_code)
    print("\n\nSentence Analysis")

    character_count = len(sentence)
    word_count = len(sentence.split())

    print("\nCharacters :", character_count)
    print("Words :", word_count)

    doc = nlp(sentence)
    sentences = list(doc.sents)
    print("Sentences :", len(sentences))

    # Sentence type
    if sentence.endswith("?"):
        print("\nSentence type : Question")
    elif sentence.endswith("!"):
        print("\nSentence type : Exclamation")
    else:
        print("\nSentence type : Statement")

    # Tone check
    positive_words = {
        "good",
        "great",
        "happy",
        "love",
        "like",
        "좋아",
        "좋은",
        "행복",
        "사랑",
    }
    negative_words = {
        "bad",
        "sad",
        "hate",
        "angry",
        "싫어",
        "나쁜",
        "슬퍼",
        "화",
    }

    lower_sentence = sentence.lower()
    positive_count = sum(1 for word in positive_words if word in lower_sentence)
    negative_count = sum(1 for word in negative_words if word in lower_sentence)

    if positive_count > negative_count:
        print("Tone : Positive")
    elif negative_count > positive_count:
        print("Tone : Negative")
    else:
        print("Tone : Neutral")

    # Sentence length
    if word_count <= 5:
        print("Sentence length : Short")
    elif word_count <= 15:
        print("Sentence length : Medium")
    else:
        print("Sentence length : Long")


def run_translation():
    # Source language
    while True:
        print("\n\nSelect the source language")
        for num, name in languages.items():
            print(f"[{num}] {name}")
        source_choice = input("Enter a number: ")
        if source_choice in languages:
            break
        print("Please try again")

    # Target language
    while True:
        print("\n\nSelect the target language")
        for num, name in languages.items():
            print(f"[{num}] {name}")
        target_choice = input("Enter a number: ")
        if target_choice in languages:
            break
        print("Please try again")

    if source_choice == target_choice:
        print("\n\nSource and target language are the same.")
        input("\n\nPress Enter to return to the menu")
        return

    # Read input.txt
    if not os.path.exists(input_file):
        print("\n\nError: input.txt not found.")
        input("\n\nPress Enter to return to the menu")
        return

    with open(input_file, "r", encoding="utf-8") as file:
        text = file.read().strip()

    if text == "":
        print("\n\ninput.txt is empty.")
        input("\n\nPress Enter to return to the menu")
        return

    source = lang_codes[languages[source_choice]]
    target = lang_codes[languages[target_choice]]
    source_name = languages[source_choice]
    target_name = languages[target_choice]

    # Chunk into 100 words
    words = text.split()
    translated_parts = []

    try:
        for i in range(0, len(words), 100):
            chunk = " ".join(words[i : i + 100])
            part = translate_text(chunk, source, target)
            translated_parts.append(part)

        translated = " ".join(translated_parts)

        print("\n" + "-" * 74)
        print("\nTranslation result:")
        print("\n" + translated)
        print("\n" + "-" * 74)

        # Summarization and GROQ API integration
        if GROQ_API_KEY:
            try:
                source_summary = summarize_with_groq(text, source_name)
                print(f"\nSummary ({source_name}):")
                print("\n" + source_summary)
                print("\n" + "-" * 74)
            except Exception as groq_err:
                print(f"\nSource summary skipped: {str(groq_err)[:250]}")
                print("-" * 74)

            try:
                target_summary = summarize_with_groq(translated, target_name)
                print(f"\nSummary ({target_name}):")
                print("\n" + target_summary)
                print("\n" + "-" * 74)
            except Exception as groq_err:
                print(f"\nTarget summary skipped: {str(groq_err)[:250]}")
                print("-" * 74)

        analyze_sentence(translated, target)
        print("\n" + "-" * 74)

        print("\nBefore translation:")
        print("\nCharacters :", len(text))
        print("Words :", len(text.split()))
        print("\n" + "-" * 74)

        print("\nAfter translation:")
        print("\nCharacters :", len(translated))
        print("Words :", len(translated.split()))
        print("\n" + "-" * 74)

        # Save history to history.txt
        history.append((text, translated))

        with open(history_file, "a", encoding="utf-8") as file:
            file.write("Original : " + text + "\n\n")
            file.write("Result : " + translated + "\n")
            file.write("-" * 30 + "\n")

    except Exception as e:
        err_msg = str(e)
        if "429" in err_msg or "too many" in err_msg.lower():
            print("Too many translation requests.")
            print("Please try again in a moment.")
        elif "456" in err_msg:
            print("Monthly free quota (500,000 characters) used up.")
        elif "403" in err_msg:
            print("Invalid API key. Check your DEEPL_KEY.")
        else:
            print("Translation error:")
            print(type(e).__name__)
            print(err_msg[:300])


# Main menu loop
while True:
    print("\n\nAI Language Assistant")
    print("[1] Translate")
    print("[2] Translation history")
    print("[3] Saved history")
    print("[4] Delete history")
    print("[5] Exit")

    first_menu = input("\n\nEnter a number: ")

    if first_menu == "2":
        print("\n\nTranslation history:")
        if not history:
            print("No history.")
        else:
            for count, (original, result) in enumerate(history, start=1):
                print(f"\n[{count}]")
                print("Original :", original)
                print("\nResult :", result)
        input("\n\nPress Enter to return to the menu")
        continue

    elif first_menu == "3":
        if os.path.exists(history_file):
            print("\n\nSaved history:\n")
            with open(history_file, "r", encoding="utf-8") as file:
                print(file.read())
        else:
            print("No saved history")
        input("\n\nPress Enter to return to the menu")
        continue

    elif first_menu == "4":
        if not os.path.exists(history_file):
            print("No history to delete")
            input("\n\nPress Enter to return to the menu")
            continue

        print("\n\nAre you sure you want to delete the history?")
        print("[1] Yes")
        print("[2] No")

        delete_choice = input("Enter a number: ")

        if delete_choice == "1":
            os.remove(history_file)
            history.clear()
            print("Translation history has been deleted")
        elif delete_choice == "2":
            print("Deletion cancelled")
        else:
            print("Please try again")

        input("\n\nPress Enter to return to the menu")
        continue

    elif first_menu == "5":
        print("Exiting program")
        break

    elif first_menu != "1":
        print("Please try again")
        continue

    run_translation()

    while True:
        print("\n\n")
        print("[1] Main menu")
        print("[2] Exit")
        menu = input("\n\nEnter a number: ")
        if menu == "1":
            break
        elif menu == "2":
            print("Exiting program")
            raise SystemExit(0)
        else:
            print("Please try again")