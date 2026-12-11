from dataclasses import dataclass
from rich import print

@dataclass
class PenguinHands:
    indent: int = 0
    question_indent: int = 0
    code: str = ""
    def move_hands(self):
        answer = "Not indexed"
        while True:
            while answer in ["Not indexed", "NaN"]:
                actions = [
                    "import",
                    "variable",
                    "print",
                    "exit"
                ]
                print("\n".join(f"{i}: {item}" for i, item in enumerate(actions)))
                raw_answer = input("Type a number to continue... ")
                answer = self.get_action(actions, raw_answer)

            if answer == "exit":
                break

            self.eval_answer(answer)
            answer = "Not indexed"
            


    def get_action(self, actions, answer):
        try:
            return actions[int(answer)]
        except ValueError:
            return "NaN"
        except IndexError:
            return "Not indexed"

    def eval_answer(self, answer):
        self.question_indent += 1
        if answer == "import":
            subanswer = self.move_subhands(["import", "from import"])
            self.question_indent += 1
            if subanswer == "import":
                self.code += "\nimport "
                self.code += self.text_answer("Insert a module name... ")
                if self.y_or_n("Have 'as'? "):
                    self.question_indent += 1
                    self.code += " as "
                    self.code += self.text_answer("Insert an alias... ")
            elif subanswer == "from import":
                self.code += "\nfrom "
                self.code += self.text_answer("Insert a module name (from)... ")
                self.code += " import "
                self.code += self.text_answer("Insert a module name (import)... ")
                
                if self.y_or_n("Have 'as'? "):
                    self.question_indent += 1
                    self.code += " as "
                    self.code += self.text_answer("Insert an alias... ")

        elif answer == "variable":
            subanswer = self.move_subhands(["annotate", "make"])
            self.question_indent += 1
            if subanswer == "make":
                self.code += "\n"
                self.code += self.text_answer("Variable name... ")
                if self.y_or_n("Annotate? "):
                    self.question_indent += 1
                    self.code += ": "
                    self.code += self.text_answer("Annotation... ")
                self.question_indent -= 1
                self.code += " = "
                self.code += self.text_answer("Assigned to... ")
            elif subanswer == "annotate":
                self.code += "\n"
                self.code += self.text_answer("Variable name... ")
                self.code += ": "
                self.code += self.text_answer("Annotation... ")

        elif answer == "print":
            self.code += "\n"
            self.code += f"print({self.text_answer("Print what... ")})"

        self.question_indent = 0


    def move_subhands(self, actions: list[str]):
        answer = "Not indexed"

        while answer in ["Not indexed", "NaN"]:
            print(f"{"    "*self.question_indent}\n".join(f"{i}: {item}" for i, item in enumerate(actions)))
            raw_answer = input(f"{"    "*self.question_indent}Type a number to continue... ")
            answer = self.get_action(actions, raw_answer)
            

        return answer



    def text_answer(self, question: str):
        return input(f"{"    "*self.question_indent}{question}")

    def y_or_n(self, question: str):
        result = ""
        while result.lower() not in ["y", "n"]:
            result = input(f"{"    "*self.question_indent}{question} [Y/n]: ")

        return True if result.lower() == "y" else False