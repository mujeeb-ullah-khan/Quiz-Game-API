# \# Quiz Game API

# 

### A REST API for a quiz game, written in Python with Flask. Players can take quizzes, submit answers, and track their scores. The project uses object-oriented programming and runs in a Docker container.

# 

# \## Features

# 

### \- Register players

### \- Create quizzes with multiple-choice questions

### \- View a quiz without the correct answers

### \- Submit answers and receive a score

### \- View a player's score history and best score

### \- Clear error messages with HTTP status codes

# 

# \## Project Structure

# 

# ```

### quiz-game-api/

### ├── app.py            # Flask REST API and routes

### ├── models.py         # Classes: User, Player, Question, Quiz

### ├── requirements.txt  # Python dependencies

### ├── Dockerfile        # Container recipe

### └── README.md

### ```

# 

# \## OOP Design

# 

# \- \*\*Encapsulation:\*\* `User` keeps its name private and exposes it through a property. The setter rejects empty names. `Question` keeps the correct answer private, so it is never sent to players.

# \- \*\*Inheritance:\*\* `Player` inherits from `User` and adds score history.

# \- \*\*Composition:\*\* `Quiz` holds a list of `Question` objects and scores a player's answers.

# 

# \## Run Locally

# 

# ```bash

# pip install -r requirements.txt

# python app.py

# ```

# 

# The server starts at `http://127.0.0.1:5000`.

# 

# \## Run with Docker

# 

# ```bash

# docker build -t quiz-game-api .

# docker run -d -p 5000:5000 --name quiz-app quiz-game-api

# ```

# 

# Stop the container with:

# 

# ```bash

# docker stop quiz-app

# docker rm quiz-app

# ```

# 

# \## API Endpoints

# 

# | Method | Endpoint | Description | Success | Errors |

# |--------|----------|-------------|---------|--------|

# | GET | `/` | Check that the API is running | 200 | - |

# | POST | `/players` | Register a player | 201 | 400 (name missing or empty) |

# | GET | `/players/<id>` | View a player's scores | 200 | 404 (player not found) |

# | POST | `/quizzes` | Create a quiz | 201 | 400 (invalid or missing fields) |

# | GET | `/quizzes/<id>` | View a quiz (no answers shown) | 200 | 404 (quiz not found) |

# | POST | `/quizzes/<id>/submit` | Submit answers and get a score | 200 | 400 (wrong number of answers), 404 (quiz or player not found) |

# 

# \## Example Requests

# 

# Register a player:

# 

# ```bash

# curl -X POST http://127.0.0.1:5000/players -H "Content-Type: application/json" -d "{\\"name\\": \\"Ali\\"}"

# ```

# 

# Create a quiz:

# 

# ```json

# {

# &#x20; "title": "Python Basics",

# &#x20; "questions": \[

# &#x20;   {"text": "2 + 2?", "options": \["3", "4", "5"], "correct\_index": 1},

# &#x20;   {"text": "Python is a?", "options": \["Snake", "Language"], "correct\_index": 1}

# &#x20; ]

# }

# ```

# 

# Submit answers (option numbers start at 0):

# 

# ```json

# {"player\_id": 1, "answers": \[1, 1]}

# ```

# 

# Response:

# 

# ```json

# {"player": "Ali", "score": 2, "total": 2}

# ```

# 

# \## Error Handling

# 

# Every route uses `try-catch`. Invalid input returns `400`, missing resources return `404`, and unexpected server errors return `500`. The API always responds with JSON, so the server never crashes on bad input.

# 

# \## Technologies

# 

# \- Python 3.12

# \- Flask 3.0.3

# \- Docker

