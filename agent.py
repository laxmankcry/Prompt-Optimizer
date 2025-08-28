class RLAgent:
    def __init__(self, action_space, state_space, learning_rate=0.01, discount_factor=0.99):
        self.action_space = action_space
        self.state_space = state_space
        self.learning_rate = learning_rate
        self.discount_factor = discount_factor
        self.q_table = self.initialize_q_table()

    def initialize_q_table(self):
        return {state: {action: 0 for action in self.action_space} for state in self.state_space}

    def select_action(self, state, exploration_rate=0.1):
        if random.uniform(0, 1) < exploration_rate:
            return random.choice(self.action_space)
        else:
            return max(self.q_table[state], key=self.q_table[state].get)

    def update_policy(self, state, action, reward, next_state):
        best_next_action = max(self.q_table[next_state], key=self.q_table[next_state].get)
        td_target = reward + self.discount_factor * self.q_table[next_state][best_next_action]
        td_error = td_target - self.q_table[state][action]
        self.q_table[state][action] += self.learning_rate * td_error