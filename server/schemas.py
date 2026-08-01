from marshmallow import Schema, fields, validate


class ExerciseSchema(Schema):
    id = fields.Int(dump_only=True)
    name = fields.Str(required=True, validate=validate.Length(min=1, error='Name cannot be empty.'))
    category = fields.Str(required=True, validate=validate.Length(min=1, error='Category cannot be empty.'))
    equipment_needed = fields.Bool(load_default=False)


class WorkoutExerciseSchema(Schema):
    id = fields.Int(dump_only=True)
    workout_id = fields.Int(dump_only=True)
    exercise_id = fields.Int(required=True)
    exercise_name = fields.Method('get_exercise_name', dump_only=True)
    reps = fields.Int(allow_none=True, validate=validate.Range(min=1, error='Reps must be positive.'))
    sets = fields.Int(allow_none=True, validate=validate.Range(min=1, error='Sets must be positive.'))
    duration_seconds = fields.Int(allow_none=True, validate=validate.Range(min=1, error='Duration must be positive.'))

    def get_exercise_name(self, obj):
        return obj.exercise.name


class WorkoutSchema(Schema):
    id = fields.Int(dump_only=True)
    date = fields.Date(required=True)
    duration_minutes = fields.Int(
        required=True,
        validate=validate.Range(min=1, error='Duration must be at least 1 minute.')
    )
    notes = fields.Str(allow_none=True)
    workout_exercises = fields.List(fields.Nested(WorkoutExerciseSchema), dump_only=True)