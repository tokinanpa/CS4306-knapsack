type Constraint = float
type Value = float


class KnapsackItem:
    """
    An item for the knapsack problem, with an associated constraint (for example, weight)
    and value.

    """

    def __init__(self, constraint: Constraint, value: Value) -> None:
        self.constraint = constraint
        self.value = value


class KnapsackProblem:
    """
    A problem statement for the knapsack problem, consisting of the items that may be
    added to the knapsack and its. total capacity.

    """

    def __init__(self, items: list[KnapsackItem], capacity: Constraint) -> None:
        self.items = items
        self.capacity = capacity


class Knapsack:
    """
    A solution to the knapsack problem, i.e. a filled knapsack.

    The items in the knapsack must be equal *by reference* to items listed in the KnapsackProblem.

    """

    def __init__(self, problem: KnapsackProblem, items: list[KnapsackItem]) -> None:
        self.problem = problem
        self.items = items
        if not self.check_valid():
            raise ValueError("Invalid knapsack contents")

    def constraint_sum(self) -> Constraint:
        return sum(map(lambda item: item.constraint, self.items))

    def value_sum(self) -> Value:
        return sum(map(lambda item: item.value, self.items))

    def check_valid(self) -> bool:
        for item in self.items:
            if item not in self.problem.items:
                return False

        if self.constraint_sum() > self.problem.capacity:
            return False

        return True
