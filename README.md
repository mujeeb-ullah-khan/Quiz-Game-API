# Quiz Game API

A REST API for a quiz game, built with Python and Flask. Players register, take quizzes, submit answers, and track their scores. It includes a simple web page and runs in Docker.
## Student Identity

- **Name:** MUJEEB ULLAH KHAN
- **NIM:** 2371020157
- **kelompok:** 18

## Video Tutorial

[Video link from Google Drive]

## Features

- Register players
- Create multiple-choice quizzes
- View a quiz without showing the correct answers
- Submit answers and get a score
- View a player's scores and best score
- Clear error messages with HTTP status codes

## Project Structure

```
quiz-game-api/
├── app.py            # Flask routes (REST API)
├── models.py         # Classes: User, Player, Question, Quiz
├── index.html        # Web page (client)
├── requirements.txt  # Python dependencies
├── Dockerfile        # Container recipe
└── README.md
```

## OOP Design

- **Encapsulation:** `User` keeps its name private. Its setter rejects empty names. `Question` keeps the correct answer private, so it is never sent to players.
- **Inheritance:** `Player` inherits from `User` and adds score history.
- **Composition:** `Quiz` holds a list of `Question` objects and scores answers.

## Run Locally

```bash
pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000/ in your browser.

## Run with Docker

```bash
docker build -t quiz-game-api .
docker run -d -p 5000:5000 --name quiz-app quiz-game-api
```

Stop and remove the container:

```bash
docker stop quiz-app
docker rm quiz-app
```

## API Endpoints

| Method | Endpoint | Description | Success | Errors |
|--------|----------|-------------|---------|--------|
| GET | `/` | Web page | 200 | - |
| GET | `/status` | Check that the API is running | 200 | - |
| POST | `/players` | Register a player | 201 | 400 |
| GET | `/players/<id>` | View a player's scores | 200 | 404 |
| POST | `/quizzes` | Create a quiz | 201 | 400 |
| GET | `/quizzes/<id>` | View a quiz (no answers shown) | 200 | 404 |
| POST | `/quizzes/<id>/submit` | Submit answers and get a score | 200 | 400, 404 |

## Example Request

Create a quiz with a JSON body:

```json
{
  "title": "Python Basics",
  "questions": [
    {"text": "2 + 2?", "options": ["3", "4", "5"], "correct_index": 1},
    {"text": "Python is a?", "options": ["Snake", "Language"], "correct_index": 1}
  ]
}
```

Submit answers (option numbers start at 0):

```json
{"player_id": 1, "answers": [1, 1]}
```

Response:

```json
{"player": "Ali", "score": 2, "total": 2}
```

## Error Handling

Every route uses `try-catch`. Invalid input returns `400`, missing resources return `404`, and unexpected errors return `500`. All responses are JSON.

## Technologies

- Python 3.12
- Flask 3.0.3
- Docker
