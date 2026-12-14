from dataclasses import dataclass
import random as r

@dataclass
class PenguinMathPatternMachine:
    maxmin: int = 5
    decimal: int = 0
    combinations: int = 3
    log: bool = False
    ops: list[str] | None = None
    self_ref: bool = True
    prev_ref: bool = True
    limit: int = 10**100
    ban_exp_self_prev: bool = True
    prev_prev_ref: bool = True
    index_ref: bool = True
    first_ref: bool = True

    def __post_init__(self):
        self.ops = self.ops or [
            "add",
            "sub",
            "mul",
            "div",
            "exp",
            "mod",
            "flodiv",
            "concat"
        ]

    def solve(self, pattern: list[int | float]):
        if not pattern:
            print("Pattern has no items")
            return None
        options: list[tuple[str, int | float]] = []
        for op in self.ops:
            for i in range(-self.maxmin*(10**self.decimal), (self.maxmin*(10**self.decimal))+1):
                i /= 10**self.decimal
                print(f"made check {i} with {op}") if self.log else None
                if op != "concat" or i >= 0:
                    options.append((op, i))
            if not self.ban_exp_self_prev or op != "exp":
                print(f"made check self with {op}") if self.log and self.self_ref else None  
                options.append((op, "self")) if self.self_ref else None
                print(f"made check prev with {op}") if self.log and self.prev_ref else None  
                options.append((op, "prev")) if self.prev_ref else None
                print(f"made check prevprev with {op}") if self.log and self.prev_prev_ref else None  
                options.append((op, "prevprev")) if self.prev_prev_ref else None
                print(f"made check index with {op}") if self.log and self.index_ref else None  
                options.append((op, "index")) if self.index_ref else None
                print(f"made check first with {op}") if self.log and self.first_ref else None  
                options.append((op, "first")) if self.first_ref else None

        expr = [[]]
        
        for comb in range(self.combinations):
            new_expr = []

            for expression in expr:
                for option in options:
                    new_expr.append(expression + [option])
            print(f"combination {comb} has been made")if self.log else None
            expr = new_expr
        winners: list[list[dict[str, str | int | float]]] = []
        for combination in expr:
            attempt = self.solve_combination(combination, pattern[0], len(pattern))
            if pattern == attempt:
                winners.append(combination)
                print(f"combination {combination} matches pattern. [green]MATCHED")if self.log else None
            else:
                print(f"combination {combination} ({attempt}) doesn't match pattern. [red]FAIL")if self.log else None

        return winners

    def read_winners(self, winners: list[list[dict[str, str | int | float]]], show_extend: bool = False, extend_length: int = 20, pattern: list | None = None):
        if not winners:
            print("There were no matching winners.")
        print(f"{len(winners)} winners")
        for i, winner in enumerate(winners, 1):
            print(f"{i}. {" and then ".join(f"{action[0]} {action[1]}" for action in winner)} {f"(This winner's pattern): {self.extend_pattern(pattern, extend_length, [winner])}" if show_extend and pattern else ""}")
            

    def extend_pattern(self, pattern: list[int | float], length: int, winners: list[list[dict[str, str | int | float]]] | None = None):
        if winners is None:
            winners = self.solve(pattern)
        if winners:
            winner = r.choice(winners)
        else:
            return []
        return self.solve_combination(winner, pattern[0], length)

    def solve_combination(self, combination: list[tuple[str, str | int | float]], first_num: int | float, length: int):
        try:
            answer = [first_num]
            for i in range(length - 1):
                to_count = answer[-1]
                prev = to_count
                prevprev = answer[-2] if len(answer) >= 2 else 0
                for action in combination:
                    op = action[0]
                    num = action[1]

                    if num == "self":
                        num = to_count
                    elif num == "prev":
                        num = prev
                    elif num == "prevprev":
                        num = prevprev
                    elif num == "index":
                        num = i + 2
                    elif num == "first":
                        num = answer[0]
                    
                    if op == "add":
                        to_count += num
                    elif op == "sub":
                        to_count -= num
                    elif op == "mul":
                        to_count *= num
                    elif op == "div":
                        to_count /= num
                    elif op == "exp":
                        to_count **= num
                    elif op == "mod":
                        to_count %= num
                    elif op == "flodiv":
                        to_count //= num
                    elif op == "concat":
                        to_count_str = str(to_count)
                        num_str = str(num)
                        to_count_str_list = to_count_str.split(".")
                        num_str_list = num_str.split(".")
                        to_count_str_list_num = to_count_str_list[0]
                        num_str_list_num = num_str_list[0]
                        combined_str_list_num = to_count_str_list_num + num_str_list_num
                        to_count_str_list_decimal = to_count_str_list[1] if len(to_count_str_list) >= 2 else "0"
                        num_str_list_decimal = num_str_list[1] if len(num_str_list) >= 2 else "0"
                        combined_str_list_decimal = to_count_str_list_decimal + num_str_list_decimal
                        combined_str_list_combined = f"{combined_str_list_num}.{combined_str_list_decimal}"
                        to_count = float(combined_str_list_combined)


                    to_count = min(self.limit, to_count)

                answer.append(to_count)

            

            return answer


        except Exception: return []
        

            

                


    def make_solve(self, op_and_i: list[tuple[str, float | int]]):
        return [{
            "op": i[0],
            "num": i[1]
        } for i in op_and_i]

        
        