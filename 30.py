from enum import IntEnum
import random
from typing import List, Tuple, Dict, Optional

class Action(IntEnum):
    PROVIDE = 0
    CONSERVE = 1
    WITHDRAW = 2

class Strategy:
    def __init__(self, my_id: int):
        self.my_id = my_id
        self.alpha = 0.2
        self.gamma = 0.9
        self.epsilon = 0.1
        self.q_table = {
            Action.PROVIDE:  [3.0, 4.0, 4.0],
            Action.CONSERVE: [2.0, 2.0, 1.0],
            Action.WITHDRAW: [0.0, 1.0, 0.0],
            None:            [1.5, 2.0, 0.5],
        }

    def _get_payoff(self, my_move: Action, opp_move: Action) -> int:
        matrix = {
            (Action.PROVIDE,  Action.PROVIDE):  3,
            (Action.PROVIDE,  Action.CONSERVE): 2,
            (Action.PROVIDE,  Action.WITHDRAW): 0,
            (Action.CONSERVE, Action.PROVIDE):  4,
            (Action.CONSERVE, Action.CONSERVE): 2,
            (Action.CONSERVE, Action.WITHDRAW): 1,
            (Action.WITHDRAW, Action.PROVIDE):  5,
            (Action.WITHDRAW, Action.CONSERVE): 3,
            (Action.WITHDRAW, Action.WITHDRAW): 1,
        }
        score = matrix.get((my_move, opp_move), 0)
        score = matrix.get((my_move, opp_move), 0)
        if my_move == Action.WITHDRAW:
            score -= 1
        return score

    def select_action(self, round_number: int, opponent_id: int, history: List[Tuple[Action, Action]]) -> Action:
        if not history:
            state = None
        else:
            state = history[-1][1]

        if history:
            last_round = history[-1]
            my_last_action = last_round[0]
            opp_last_action = last_round[1]
            prev_state = history[-2][1] if len(history) > 1 else None
            reward = self._get_payoff(my_last_action, opp_last_action)
            max_future_q = max(self.q_table[opp_last_action])
            current_q = self.q_table[prev_state][my_last_action]
            new_q = current_q + self.alpha * (reward + (self.gamma * max_future_q) - current_q)
            self.q_table[prev_state][my_last_action] = new_q

        if random.random() < self.epsilon:
            return random.choice(list(Action))

        q_values = self.q_table[state]
        best_action = q_values.index(max(q_values))
        best_action = q_values.index(max(q_values))
                

        return Action(best_action)
