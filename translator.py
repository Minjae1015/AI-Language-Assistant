import os
import json
import urllib.request
import urllib.parse
import spacy

# Languages
languages = {
    "1": "Korean",
    "2": "English",
    "3": "Japanese",
    "4": "Chinese (Simplified)",
    "5": "French",
    "6": "German",
    "7": "Spanish"
}

lang_codes = {
    "Korean": "ko",
    "English": "en",
    "Japanese": "ja",
    "Chinese (Simplified)": "zh-CN",
    "French": "fr",
    "German": "de",
    "Spanish": "es"
}

# DeepL codes
deepl_source = {
    "ko": "KO", "en": "EN", "ja": "JA",
    "zh-CN": "ZH", "fr": "FR", "de": "DE", "es": "ES"
}

deepl_target = {
    "ko": "KO", "en": "EN-US", "ja": "JA",
    "zh-CN": "ZH-HANS", "fr": "FR", "de": "DE", "es": "ES"
}

DEEPL_KEY = os.environ.get("DEEPL_KEY")

# File paths
base_dir = os.path.dirname(os.path.abspath(__file__))
input_file = os.path.join(base_dir, "input.txt")
history_file = os.path.join(base_dir, "history.txt")
history = []

# spaCy models + simple cache so we don't reload them every time
spacy_models = {
    "ko": "ko_core_news_sm",
    "en": "en_core_web_sm",
    "ja": "ja_core_news_sm",
    "zh-CN": "zh_core_web_sm",
    "fr": "fr_core_news_sm",
    "de": "de_core_news_sm",
    "es": "es_core_news_sm"
}

_loaded_nlp = {}


def get_nlp_model(lang_code):
    if lang_code in _loaded_nlp:
        return _loaded_nlp[lang_code]

    model_name = spacy_models.get(lang_code, "en_core_web_sm")
    try:
        nlp = spacy.load(model_name)
    except OSError:
        print(f"Warning: spaCy model '{model_name}' not installed. Falling back to 'en_core_web_sm'.")
        if "en_core_web_sm" not in _loaded_nlp:
            _loaded_nlp["en_core_web_sm"] = spacy.load("en_core_web_sm")
        nlp = _loaded_nlp["en_core_web_sm"]

    _loaded_nlp[lang_code] = nlp
    return nlp


# DeepL API call
def translate_text(text, source, target):
    if not DEEPL_KEY:
        raise Exception("DEEPL_KEY is not set")

    data = urllib.parse.urlencode({
        "text": text,
        "source_lang": deepl_source[source],
        "target_lang": deepl_target[target]
    }).encode("utf-8")

    req = urllib.request.Request(
        "https://api-free.deepl.com/v2/translate",
        data=data,
        headers={"Authorization": "DeepL-Auth-Key " + DEEPL_KEY}
    )

    with urllib.request.urlopen(req, timeout=30) as response:
        result = json.loads(response.read().decode("utf-8"))

    return result["translations"][0]["text"]


# Sentence analysis
def analyze_sentence(sentence, lang_code="en"):
    nlp = get_nlp_model(lang_code)
    print("\n\nAI Sentence Analysis")

    character_count = len(sentence)
    word_count = len(sentence.split())

    print("\nCharacters :", character_count)
    print("Words :", word_count)

    doc = nlp(sentence)
    sentences = list(doc.sents)
    print("Sentences :", len(sentences))

    nouns = [token.text for token in doc if token.pos_ == "NOUN"]
    if len(nouns) > 0:
        print("Nouns :", ", ".join(nouns))
    else:
        print("Nouns : None")

    entities = [f"{ent.text} ({ent.label_})" for ent in doc.ents]
    if len(entities) > 0:
        print("Entities :", ", ".join(entities))
    else:
        print("Entities : None")

    if sentence.endswith("?"):
        print("\nSentence type : Question")
    elif sentence.endswith("!"):
        print("\nSentence type : Exclamation")
    else:
        print("\nSentence type : Statement")

    # Quick tone check
    positive_words = [
        "good", "great", "happy", "love", "like",
        "좋아", "좋은", "행복", "사랑"
    ]

    negative_words = [
        "bad", "sad", "hate", "angry",
        "싫어", "나쁜", "슬퍼", "화"
    ]

    positive_count = 0
    negative_count = 0
    lower_sentence = sentence.lower()

    for word in positive_words:
        if word in lower_sentence:
            positive_count += 1

    for word in negative_words:
        if word in lower_sentence:
            negative_count += 1

    if positive_count > negative_count:
        print("Tone : Positive")
    elif negative_count > positive_count:
        print("Tone : Negative")
    else:
        print("Tone : Neutral")

    if word_count <= 5:
        print("Sentence length : Short")
    elif word_count <= 15:
        print("Sentence length : Medium")
    else:
        print("Sentence length : Long")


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
        if len(history) == 0:
            print("No history.")
        else:
            count = 1
            for original, result in history:
                print(f"\n[{count}]")
                print("Original :", original)
                print("\nResult :", result)
                count += 1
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
        exit()

    elif first_menu != "1":
        print("Please try again")
        continue

    # Pick source language
    while True:
        print("\n\nSelect the source language")
        for num, name in languages.items():
            print(f"[{num}] {name}")
        source_choice = input("Enter a number: ")
        if source_choice in languages:
            break
        print("Please try again")

    # Pick target language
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
        continue

    # Read input.txt
    if not os.path.exists(input_file):
        print("\n\nError: input.txt not found.")
        input("\n\nPress Enter to return to the menu")
        continue

    with open(input_file, "r", encoding="utf-8") as file:
        text = file.read().strip()

    if text == "":
        print("\n\ninput.txt is empty.")
        input("\n\nPress Enter to return to the menu")
        continue

    source = lang_codes[languages[source_choice]]
    target = lang_codes[languages[target_choice]]

    # Chunk into 100 words before sending to DeepL
    words = text.split()
    translated_parts = []

    try:
        for i in range(0, len(words), 100):
            chunk = " ".join(words[i:i + 100])
            part = translate_text(chunk, source, target)
            translated_parts.append(part)

        translated = " ".join(translated_parts)

        print("\n--------------------------------------------------------------------------")
        print("\nTranslation result:")
        print("\n" +translated)
        print("\n--------------------------------------------------------------------------")

        analyze_sentence(translated, target)
        print("\n--------------------------------------------------------------------------")

        print("\nBefore translation:")
        print("\nCharacters :", len(text))
        print("Words :", len(text.split()))
        print("\n--------------------------------------------------------------------------")

        print("\nAfter translation:")
        print("\nCharacters :", len(translated))
        print("Words :", len(translated.split()))
        print("\n--------------------------------------------------------------------------")

        history.append((text, translated))

        with open(history_file, "a", encoding="utf-8") as file:
            file.write("Original : " + text + "\n\n")
            file.write("Result : " + translated + "\n")
            file.write("-" * 30 + "\n")

    except Exception as e:
        if "429" in str(e) or "too many" in str(e).lower():
            print("Too many translation requests.")
            print("Please try again in a moment.")
        elif "456" in str(e):
            print("Monthly free quota (500,000 characters) used up.")
        elif "403" in str(e):
            print("Invalid API key. Check your DEEPL_KEY.")
        else:
            print("Translation error:")
            print(type(e).__name__)
            print(str(e)[:300])

    while True:
        print("\n\n")
        print("[1] Main menu")
        print("[2] Exit")
        menu = input("\n\nEnter a number: ")
        if menu == "1":
            break
        elif menu == "2":
            print("Exiting program")
            exit()
        else:
            print("Please try again")