from enum import IntEnum
from typing import List, Tuple

class Action(IntEnum):
    PROVIDE = 0
    CONSERVE = 1
    WITHDRAW = 2

class Strategy:
    def __init__(self, my_id: int):
        self.my_id = my_id

    def select_action(
        self,
        round_number: int,
        opponent_id: int,
        history: List[Tuple[Action, Action]]
    ):
        if not history:
            return Action.PROVIDE

        opp_actions = [h[1] for h in history]
        opp_last = opp_actions[-1]

        withdraw_rate = opp_actions.count(Action.WITHDRAW) / len(opp_actions)

        if opp_last == Action.PROVIDE:
            return Action.CONSERVE

        if opp_last == Action.WITHDRAW:
            if withdraw_rate > 0.5:
                return Action.CONSERVE
            return Action.WITHDRAW
        x = Action.PROVIDE
        return x
