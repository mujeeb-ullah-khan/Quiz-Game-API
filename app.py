from flask import Flask, jsonify, request, send_from_directory
from models import Question, Quiz, Player

app = Flask(__name__)

# In-memory storage: dictionaries that map an ID to an object
quizzes = {}
players = {}
next_quiz_id = 1
next_player_id = 1


def error(message, status):
    """Return a JSON error with an HTTP status code."""
    return jsonify(error=message), status


@app.route("/")
def home():
    # Serve the web page (the client) from the same server
    return send_from_directory(app.root_path, "index.html")


@app.route("/status")
def status():
    return jsonify(message="Quiz Game API is running")


@app.route("/players", methods=["POST"])
def register_player():
    global next_player_id
    try:
        data = request.get_json(silent=True)
        if not data or "name" not in data:
            return error("Field 'name' is required", 400)
        player = Player(data["name"])
        player_id = next_player_id
        players[player_id] = player
        next_player_id += 1
        return jsonify(id=player_id, name=player.name), 201
    except ValueError as e:
        return error(str(e), 400)
    except Exception:
        return error("Something went wrong on the server", 500)


@app.route("/quizzes", methods=["POST"])
def create_quiz():
    global next_quiz_id
    try:
        data = request.get_json(silent=True)
        if not data or "title" not in data or "questions" not in data:
            return error("Fields 'title' and 'questions' are required", 400)

        quiz = Quiz(data["title"])
        for item in data["questions"]:
            quiz.add_question(Question(item["text"], item["options"], item["correct_index"]))

        if not quiz.questions:
            return error("A quiz needs at least one question", 400)

        quiz_id = next_quiz_id
        quizzes[quiz_id] = quiz
        next_quiz_id += 1
        return jsonify(id=quiz_id, title=quiz.title, total_questions=len(quiz.questions)), 201
    except KeyError as e:
        return error(f"Missing field in question: {e}", 400)
    except (ValueError, TypeError) as e:
        return error(str(e), 400)
    except Exception:
        return error("Something went wrong on the server", 500)


@app.route("/quizzes/<int:quiz_id>", methods=["GET"])
def get_quiz(quiz_id):
    try:
        quiz = quizzes.get(quiz_id)
        if quiz is None:
            return error("Quiz not found", 404)
        # to_dict() without answers, so players can't see the correct answers
        return jsonify(id=quiz_id, **quiz.to_dict())
    except Exception:
        return error("Something went wrong on the server", 500)


@app.route("/quizzes/<int:quiz_id>/submit", methods=["POST"])
def submit_quiz(quiz_id):
    try:
        quiz = quizzes.get(quiz_id)
        if quiz is None:
            return error("Quiz not found", 404)

        data = request.get_json(silent=True)
        if not data or "player_id" not in data or "answers" not in data:
            return error("Fields 'player_id' and 'answers' are required", 400)

        player = players.get(data["player_id"])
        if player is None:
            return error("Player not found", 404)

        answers = data["answers"]
        if not isinstance(answers, list) or not all(isinstance(a, int) for a in answers):
            return error("'answers' must be a list of option numbers", 400)

        score = quiz.submit(player, answers)
        return jsonify(player=player.name, score=score, total=len(quiz.questions)), 200
    except ValueError as e:
        return error(str(e), 400)
    except Exception:
        return error("Something went wrong on the server", 500)


@app.route("/players/<int:player_id>", methods=["GET"])
def get_player(player_id):
    try:
        player = players.get(player_id)
        if player is None:
            return error("Player not found", 404)
        return jsonify(id=player_id, name=player.name, scores=player.scores, best_score=player.best_score())
    except Exception:
        return error("Something went wrong on the server", 500)


if __name__ == "__main__":
    # host 0.0.0.0 lets Docker reach the server later
    app.run(host="0.0.0.0", port=5000, debug=False)