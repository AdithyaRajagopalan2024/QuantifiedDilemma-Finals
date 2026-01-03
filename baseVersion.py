from enum import IntEnum
from typing import List, Tuple

class Action(IntEnum):
    PROVIDE = 0
    CONSERVE = 1
    WITHDRAW = 2

class Strategy:
    def __init__(self, my_id: int):
        self.my_id = my_id

    def select_action(self, round_number: int, opponent_id: int, history: List[Tuple[Action, Action]]):
        if not history:
            return Action.PROVIDE

        opp_history = [h[1] for h in history]
        
        if opp_history[-1] == Action.WITHDRAW:
            return Action.CONSERVE

        if len(opp_history) >= 2 and opp_history[-1] == Action.CONSERVE and opp_history[-2] == Action.CONSERVE:
            if round_number % 12 == 0:
                return Action.PROVIDE
            return Action.CONSERVE

        return Action.PROVIDE