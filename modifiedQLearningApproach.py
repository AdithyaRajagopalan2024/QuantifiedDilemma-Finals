from enum import IntEnum
import random
from typing import List, Tuple, Optional, Dict


class Action(IntEnum):
    PROVIDE = 0
    CONSERVE = 1
    WITHDRAW = 2


class Strategy:
    def __init__(self, my_id: int):
        self.my_id = my_id

        # Q-learning hyperparameters
        self.alpha = 0.2
        self.gamma = 0.9
        self.epsilon = 0.1

        # Q-table: state -> action values
        # state = (my_last_action, opp_last_action) or None for start
        self.q_table: Dict[Optional[Tuple[Action, Action]], list] = {}

    def _get_q(self, state):
        if state not in self.q_table:
            self.q_table[state] = [0.0, 0.0, 0.0]
        return self.q_table[state]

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
        return matrix[(my_move, opp_move)]

    def select_action(
        self,
        round_number: int,
        opponent_id: int,
        history: List[Tuple[Action, Action]]
    ) -> Action:

        if not history:
            state = None
        else:
            state = (history[-1][0], history[-1][1])

        if len(history) >= 2:
            prev_state = (history[-2][0], history[-2][1])
            my_last_action, opp_last_action = history[-1]

            reward = self._get_payoff(my_last_action, opp_last_action)

            prev_q = self._get_q(prev_state)
            current_q = self._get_q(state)

            best_future = max(current_q)

            prev_q[my_last_action] += self.alpha * (
                reward + self.gamma * best_future - prev_q[my_last_action]
            )

        if random.random() < self.epsilon:
            return random.choice(list(Action))

        q_values = self._get_q(state)
        max_q = max(q_values)
        best_actions = [a for a, v in enumerate(q_values) if v == max_q]

        return Action(random.choice(best_actions))
