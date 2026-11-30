class User:
    """Base class for anyone who uses the quiz app."""

    def __init__(self, name):
        self.__name = name  # two underscores = private (encapsulation)

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, value):
        if not value or not value.strip():
            raise ValueError("Name cannot be empty")
        self.__name = value.strip()

    def describe(self):
        return f"User: {self.__name}"


class Player(User):
    """A player is a User who also keeps a score history (inheritance)."""

    def __init__(self, name):
        super().__init__(name)
        self.scores = []

    def add_score(self, score):
        self.scores.append(score)

    def best_score(self):
        return max(self.scores) if self.scores else 0