from dataclasses import dataclass
from ... import penglang as pl
from .. import pengsymbol as ps
# ENABLE2K
@dataclass
class PenguinWordLadder:
    start: str
    end: str
    turn: int = 1

    def play(self, show_valid: bool = False):
        from .pengwordladderset import WORDS
        current = self.start
        chain: list[str] = []
        while current != self.end:
            chain.append(current)
            pl.say(f"Current word: {current}")
            pl.say(f"Target: {self.end}")
            pl.say(f"Turn {self.turn}")
            pl.say(f"Chain: {" -> ".join(chain)}")
            pl.say(f"Valid next words: {", ".join(self.all_one_letter_differences(current) & WORDS)}") if show_valid else None
            next_word = "penguin placeholder"
            while not self.validation(next_word, current):
                next_word = pl.penguin_ask("Choose your next word > ")
            pl.say("Valid!")
            self.turn += 1
            
            current = next_word
        chain.append(current)
        pl.say(f"Congrats! Final chain: {" -> ".join(chain)}")

        return chain

    def validation(self, next_word: str, current_word: str):
        from .pengwordladderset import WORDS
        if next_word == "penguin placeholder":
            return False
        valid_words = self.all_one_letter_differences(current_word) & WORDS
        if next_word not in valid_words:
            pl.say("Not a valid word!")
            return False
        return True

    def all_one_letter_differences(self, word: str) -> set:
        all_words = set()
        for i, _ in enumerate(word):
            for letter in ps.alphabet:
                list_of_word = list(word)
                list_of_word[i] = letter
                one_letter_difference_of_word = "".join(list_of_word)
                all_words.add(one_letter_difference_of_word)

        return all_words

    def bot_play(self, log: bool = False):
        from .pengwordladderset import WORDS
        chain = []
        current = self.start
        while current != self.end:
            chain.append(current)
            all_words = self.all_one_letter_differences(current) & WORDS
            all_scores = self.score_words(all_words, self.end)
            all_words_list = list(all_words)
            all_words_list.sort(key = lambda word: all_scores.get(word, 0), reverse=True)
            for word in all_words_list:
                if word not in chain:
                    current = word
                    break
            else: return chain
            pl.say(f"Chosen: {current}") if log else None
        chain.append(current)
        return chain

    def score_words(self, all_words: list[str], final: str):
        scores = {}
        
        for word in all_words:
            score = 0
            for i, letter in enumerate(word):
                score += 1 if letter == final[i] else 0
            scores[word] = score
        return scores

    def play_against_bot(self):
        bot_chain = self.bot_play()
        current = self.start
        chain: list[str] = []
        while current != self.end:
            chain.append(current)
            pl.say(f"Current word: {current}")
            pl.say(f"Target: {self.end}")
            pl.say(f"Turn {self.turn}")
            pl.say(f"Chain: {" -> ".join(chain)}")
            pl.say(f"Bot chain: {" -> ".join(bot_chain[:self.turn])}")
            next_word = "penguin placeholder"
            while not self.validation(next_word, current):
                next_word = pl.penguin_ask("Choose your next word > ")
            pl.say("Valid!")
            self.turn += 1
            
            current = next_word
            if self.turn >= len(bot_chain) and bot_chain[-1] == self.end:
                pl.say(f"The bot wins! Final chain: {" -> ".join(chain)}, bot chain: {" -> ".join(bot_chain)}")

        pl.say(f"Congrats! Final chain: {" -> ".join(chain)}, bot chain: {" -> ".join(bot_chain)}")

        return chain

    def format(self, spec: str):
        return spec.join(self.bot_play())

    def __format__(self, format_spec):
        return self.format(format_spec)

    def __call__(self, show_valid: bool = False):
        return self.play(show_valid)

    def __str__(self):
        return " -> ".join(self.bot_play())