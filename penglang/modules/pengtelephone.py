from dataclasses import dataclass
from translatepy.translators.google import GoogleTranslate
from translatepy.translators.base import BaseTranslator
from random import choice
from rich import print


@dataclass
class PenguinTelephone:
    languages: list[str] | None = None
    penguins: int = 5
    translator: BaseTranslator | None = None

    def __post_init__(self):
        self.languages = self.languages or ['auto', 'af', 'sq', 'am', 'ar', 'hy', 'az', 'eu', 'be', 'bn', 'bs', 'bg', 'my', 'ca', 'ca', 'zh-cn', 'co', 'cs', 'da', 'nl', 'nl', 'en', 'eo', 'et', 'fi', 'fr', 'fy', 'ka', 'de', 'gd', 'gd', 'ga', 'gl', 'el', 'gu', 'ht', 'ht', 'ha', 'he', 'hi', 'hr', 'hu', 'ig', 'is', 'id', 'it', 'ja', 'kn', 'kk', 'km', 'ky', 'ky', 'ko', 'ku', 'lo', 'la', 'lv', 'lt', 'lb', 'lb', 'mk', 'ml', 'mi', 'mr', 'ms', 'mg', 'mt', 'mn', 'ne', 'no', 'ny', 'ny', 'ny', 'or', 'pa', 'pa', 'fa', 'pl', 'pt', 'ps', 'ps', 'ro', 'ro', 'ro', 'ru', 'si', 'si', 'sk', 'sl', 'sm', 'sn', 'sd', 'so', 'st', 'es', 'es', 'sr', 'su', 'sw', 'sv', 'ta', 'te', 'tg', 'tl', 'th', 'tr', 'ug', 'ug', 'uk', 'ur', 'uz', 'vi', 'cy', 'xh', 'yi', 'yo', 'zu', 'zh']
        self.translator = self.translator or GoogleTranslate()

    def play(self, base_speech: str = "Penguin telephone", base_language: str = "en", log: bool = False, show_meaning: bool = False):
        current_speech = base_speech
        current_language = base_language
        for penguin in range(self.penguins):
            next_language = choice(self.languages)
            print(f"Penguin {penguin} hears {current_language} and speaks {next_language} to the next") if log else None
            temp = current_speech
            current_speech = self.translator.translate(current_speech, next_language, current_language).result if next_language != current_language else current_speech
            if show_meaning:
                meaning = self.translator.translate(current_speech, base_language, next_language).result if next_language != base_language else f"text is already in {base_language}"
                print(f"    '{temp}' -> '{current_speech}' ('{meaning}')") if log else None
            else:
                print(f"    '{temp}' -> '{current_speech}'") if log else None
            current_language = next_language
        print(f"Penguin {penguin + 1} hears {current_language} and speaks {base_language}") if log else None
        temp = current_speech
        current_speech = self.translator.translate(current_speech, base_language, current_language).result if base_language != current_language else current_speech
        print(f"    '{temp}' -> '{current_speech}'") if log else None
        return current_speech