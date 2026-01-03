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
            return Action.WITHDRAW
        opp_actions = [h[1] for h in history]
        opp_last = opp_actions[-1]

        if opp_last == Action.WITHDRAW:
            return Action.CONSERVE

        return Action.WITHDRAW

