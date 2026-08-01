# Workout Tracker API

A Flask REST API for tracking workouts and the exercises performed within them. Built for personal trainers to log workouts, maintain a reusable library of exercises, and record reps, sets, or duration for each exercise within a specific workout session.

## Description

This API manages three related resources:

- **Exercises** — a reusable library of movements (e.g. Push Ups, Running), each with a category and whether equipment is needed.
- **Workouts** — individual training sessions with a date, duration, and notes.
- **WorkoutExercises** — the join between a workout and an exercise, tracking reps, sets, and/or duration for that specific exercise within that specific workout.

An exercise can belong to many workouts, and a workout can include many exercises, with reps/sets/duration tracked per pairing.

## Installation

Clone the repo:

```bash
git clone git@github.com:irene419/workout-tracker-api.git
cd workout-tracker-api
```

Install dependencies with Pipenv:

```bash
pipenv install
pipenv shell
```

Move into the server directory (all commands from here on assume you're inside `server/`):

```bash
cd server
```

Initialize and apply the database migrations:

```bash
flask db upgrade head
```

Seed the database with example data:

```bash
python seed.py
```

## Running the App

```bash
python app.py
```

The API runs at `http://localhost:5555`.

## API Endpoints

| Method | Route | Description |
|--------|-------|-------------|
| GET | `/workouts` | List all workouts |
| GET | `/workouts/<id>` | Get a single workout, including its linked exercises with reps/sets/duration |
| POST | `/workouts` | Create a new workout (requires `date`, `duration_minutes`; `notes` optional) |
| DELETE | `/workouts/<id>` | Delete a workout and its associated workout_exercises |
| GET | `/exercises` | List all exercises |
| GET | `/exercises/<id>` | Get a single exercise, including the workouts it's used in |
| POST | `/exercises` | Create a new exercise (requires `name`, `category`; `equipment_needed` optional) |
| DELETE | `/exercises/<id>` | Delete an exercise and its associated workout_exercises |
| POST | `/workouts/<workout_id>/exercises/<exercise_id>/workout_exercises` | Add an exercise to a workout, with optional `reps`, `sets`, `duration_seconds` |

### Example: Create a workout

```bash
curl -X POST http://localhost:5555/workouts \
  -H "Content-Type: application/json" \
  -d '{"date": "2026-08-01", "duration_minutes": 45, "notes": "Upper body day"}'
```

### Example: Add an exercise to a workout

```bash
curl -X POST http://localhost:5555/workouts/1/exercises/2/workout_exercises \
  -H "Content-Type: application/json" \
  -d '{"reps": 12, "sets": 4}'
```

## Validations

- **Table constraints:** workout duration must be positive; a given exercise can only be linked once per workout (no duplicate join rows).
- **Model validations:** exercise names can't be blank; workout duration must be a positive number of minutes; a workout_exercise must have at least one of reps, sets, or duration_seconds set.
- **Schema validations:** exercise name/category can't be blank; workout duration and workout_exercise reps/sets/duration_seconds must be positive numbers.

## Project Structure

```
workout-tracker-api/
├── Pipfile
├── Pipfile.lock
├── .gitignore
└── server/
    ├── app.py           # Flask app and route definitions
    ├── models.py        # SQLAlchemy models, relationships, constraints, validations
    ├── schemas.py        # Marshmallow schemas for serialization/validation
    ├── seed.py           # Populates the database with example data
    └── migrations/       # Flask-Migrate/Alembic migration history
```