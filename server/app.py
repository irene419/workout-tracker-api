from datetime import datetime
from flask import Flask, make_response, request, jsonify
from flask_migrate import Migrate

from models import db, Exercise, Workout, WorkoutExercise

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

migrate = Migrate(app, db)

db.init_app(app)


def exercise_to_dict(exercise):
    return {
        'id': exercise.id,
        'name': exercise.name,
        'category': exercise.category,
        'equipment_needed': exercise.equipment_needed
    }


def workout_exercise_to_dict(we):
    return {
        'id': we.id,
        'exercise_id': we.exercise_id,
        'exercise_name': we.exercise.name,
        'reps': we.reps,
        'sets': we.sets,
        'duration_seconds': we.duration_seconds
    }


def workout_to_dict(workout, include_exercises=False):
    data = {
        'id': workout.id,
        'date': str(workout.date),
        'duration_minutes': workout.duration_minutes,
        'notes': workout.notes
    }
    if include_exercises:
        data['workout_exercises'] = [workout_exercise_to_dict(we) for we in workout.workout_exercises]
    return data


@app.route('/workouts', methods=['GET'])
def get_workouts():
    workouts = Workout.query.all()
    return jsonify([workout_to_dict(w) for w in workouts])


@app.route('/workouts/<int:id>', methods=['GET'])
def get_workout(id):
    workout = Workout.query.get(id)
    if workout is None:
        return jsonify({'error': f'Workout {id} not found'}), 404
    return jsonify(workout_to_dict(workout, include_exercises=True))


@app.route('/workouts', methods=['POST'])
def create_workout():
    data = request.get_json()

    if not data or 'date' not in data or 'duration_minutes' not in data:
        return jsonify({'error': 'date and duration_minutes are required'}), 400

    try:
        workout_date = datetime.strptime(data['date'], '%Y-%m-%d').date()
    except (ValueError, TypeError):
        return jsonify({'error': 'date must be in YYYY-MM-DD format'}), 400

    try:
        workout = Workout(
            date=workout_date,
            duration_minutes=data['duration_minutes'],
            notes=data.get('notes', '')
        )
        db.session.add(workout)
        db.session.commit()
    except ValueError as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400

    return jsonify(workout_to_dict(workout)), 201


@app.route('/workouts/<int:id>', methods=['DELETE'])
def delete_workout(id):
    workout = Workout.query.get(id)
    if workout is None:
        return jsonify({'error': f'Workout {id} not found'}), 404

    db.session.delete(workout)
    db.session.commit()
    return jsonify({'message': f'Workout {id} deleted'}), 200


@app.route('/exercises', methods=['GET'])
def get_exercises():
    exercises = Exercise.query.all()
    return jsonify([exercise_to_dict(e) for e in exercises])


@app.route('/exercises/<int:id>', methods=['GET'])
def get_exercise(id):
    exercise = Exercise.query.get(id)
    if exercise is None:
        return jsonify({'error': f'Exercise {id} not found'}), 404

    data = exercise_to_dict(exercise)
    data['workouts'] = [workout_to_dict(w) for w in exercise.workouts]
    return jsonify(data)


@app.route('/exercises', methods=['POST'])
def create_exercise():
    data = request.get_json()

    if not data or 'name' not in data or 'category' not in data:
        return jsonify({'error': 'name and category are required'}), 400

    try:
        exercise = Exercise(
            name=data['name'],
            category=data['category'],
            equipment_needed=data.get('equipment_needed', False)
        )
        db.session.add(exercise)
        db.session.commit()
    except ValueError as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400

    return jsonify(exercise_to_dict(exercise)), 201


@app.route('/exercises/<int:id>', methods=['DELETE'])
def delete_exercise(id):
    exercise = Exercise.query.get(id)
    if exercise is None:
        return jsonify({'error': f'Exercise {id} not found'}), 404

    db.session.delete(exercise)
    db.session.commit()
    return jsonify({'message': f'Exercise {id} deleted'}), 200


@app.route('/workouts/<int:workout_id>/exercises/<int:exercise_id>/workout_exercises', methods=['POST'])
def add_exercise_to_workout(workout_id, exercise_id):
    workout = Workout.query.get(workout_id)
    exercise = Exercise.query.get(exercise_id)

    if workout is None:
        return jsonify({'error': f'Workout {workout_id} not found'}), 404
    if exercise is None:
        return jsonify({'error': f'Exercise {exercise_id} not found'}), 404

    data = request.get_json() or {}

    try:
        workout_exercise = WorkoutExercise(
            workout_id=workout_id,
            exercise_id=exercise_id,
            reps=data.get('reps'),
            sets=data.get('sets'),
            duration_seconds=data.get('duration_seconds')
        )
        db.session.add(workout_exercise)
        db.session.commit()
    except ValueError as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400

    return jsonify(workout_exercise_to_dict(workout_exercise)), 201


if __name__ == '__main__':
    app.run(port=5555, debug=True)