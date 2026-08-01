#!/usr/bin/env python3

from app import app
from models import db, Exercise, Workout, WorkoutExercise
from datetime import date

with app.app_context():
    print("Clearing existing data...")
    WorkoutExercise.query.delete()
    Workout.query.delete()
    Exercise.query.delete()

    print("Seeding exercises...")
    push_ups = Exercise(name="Push Ups", category="strength", equipment_needed=False)
    squats = Exercise(name="Squats", category="strength", equipment_needed=False)
    bench_press = Exercise(name="Bench Press", category="strength", equipment_needed=True)
    running = Exercise(name="Running", category="cardio", equipment_needed=False)
    cycling = Exercise(name="Cycling", category="cardio", equipment_needed=True)

    db.session.add_all([push_ups, squats, bench_press, running, cycling])
    db.session.commit()

    print("Seeding workouts...")
    workout_1 = Workout(date=date(2026, 7, 20), duration_minutes=45, notes="Morning strength session")
    workout_2 = Workout(date=date(2026, 7, 22), duration_minutes=30, notes="Quick cardio session")

    db.session.add_all([workout_1, workout_2])
    db.session.commit()

    print("Linking exercises to workouts...")
    we_1 = WorkoutExercise(workout_id=workout_1.id, exercise_id=push_ups.id, reps=15, sets=3)
    we_2 = WorkoutExercise(workout_id=workout_1.id, exercise_id=squats.id, reps=12, sets=4)
    we_3 = WorkoutExercise(workout_id=workout_1.id, exercise_id=bench_press.id, reps=8, sets=3)
    we_4 = WorkoutExercise(workout_id=workout_2.id, exercise_id=running.id, duration_seconds=1200)
    we_5 = WorkoutExercise(workout_id=workout_2.id, exercise_id=cycling.id, duration_seconds=600)

    db.session.add_all([we_1, we_2, we_3, we_4, we_5])
    db.session.commit()

    print(f"Done! Seeded {Exercise.query.count()} exercises, "
          f"{Workout.query.count()} workouts, "
          f"{WorkoutExercise.query.count()} workout_exercises.")