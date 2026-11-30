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


class Question:
    """One quiz question with answer options. The correct answer stays private."""

    def __init__(self, text, options, correct_index):
        if not text or not text.strip():
            raise ValueError("Question text cannot be empty")
        if len(options) < 2:
            raise ValueError("A question needs at least 2 options")
        if not 0 <= correct_index < len(options):
            raise ValueError("correct_index is out of range")
        self.text = text.strip()
        self.__options = list(options)
        self.__correct_index = correct_index

    @property
    def options(self):
        return list(self.__options)  # returns a copy, so the list can't be changed from outside

    def is_correct(self, choice_index):
        return choice_index == self.__correct_index

    def to_dict(self, include_answer=False):
        data = {"text": self.text, "options": self.__options}
        if include_answer:
            data["correct_index"] = self.__correct_index
        return data


class Quiz:
    """A quiz is a list of questions. It can score a player's answers."""

    def __init__(self, title):
        if not title or not title.strip():
            raise ValueError("Quiz title cannot be empty")
        self.title = title.strip()
        self.questions = []

    def add_question(self, question):
        self.questions.append(question)

    def submit(self, player, answers):
        if len(answers) != len(self.questions):
            raise ValueError(f"Expected {len(self.questions)} answers, got {len(answers)}")
        score = sum(1 for q, a in zip(self.questions, answers) if q.is_correct(a))
        player.add_score(score)
        return score

    def to_dict(self):
        return {"title": self.title, "questions": [q.to_dict() for q in self.questions]}