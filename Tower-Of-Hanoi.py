from abc import ABC, abstractmethod

class AbstractState(ABC):
    @abstractmethod
    def __eq__(self, other):
        pass

    @abstractmethod
    def __hash__(self):
        pass

    @abstractmethod
    def __str__(self):
        pass


class AbstractProblem(ABC):
    def __init__(self, start_state):
        self.start_state = start_state

    @abstractmethod
    def is_goal(self, state):
        pass

    @abstractmethod
    def expand(self, state):
        pass

    def apply_action(self, state, action):
        return action


class HanoiConfig(AbstractState):
    def __init__(self, rods):
        self.rods = tuple(tuple(r) for r in rods)

    def __eq__(self, other):
        return isinstance(other, HanoiConfig) and self.rods == other.rods

    def __hash__(self):
        return hash(self.rods)

    def __str__(self):
        return f"Rods: {self.rods}"


class TowerOfHanoi(AbstractProblem):
    def __init__(self, disks):
        initial = HanoiConfig((tuple(range(disks, 0, -1)), (), ()))
        super().__init__(initial)
        self.disks = disks
        self.goal_state = HanoiConfig(((), (), tuple(range(disks, 0, -1))))

    def is_goal(self, state):
        return state == self.goal_state

    def expand(self, state):
        possible_states = []
        for src in range(3):
            if not state.rods[src]:
                continue
            top_disk = state.rods[src][-1]
            for dst in range(3):
                if src == dst:
                    continue
                if state.rods[dst] and state.rods[dst][-1] < top_disk:
                    continue
                temp_rods = [list(r) for r in state.rods]
                disk_moved = temp_rods[src].pop()
                temp_rods[dst].append(disk_moved)
                next_state = HanoiConfig(temp_rods)
                move = (src, dst)
                possible_states.append((move, next_state))
        return possible_states
