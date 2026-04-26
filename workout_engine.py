"""
GymBuddy — Workout Generation Engine
Generates personalized routines based on user profile, equipment, goals, and split style.
"""

import random
from datetime import date, timedelta
from database import (
    get_exercises_by_muscle_and_equipment,
    save_workout_schedule,
    get_schedule_for_week,
)

# ── Standard Split Templates ────────────────────────────────────────

SPLIT_TEMPLATES = {
    2: {"name": "Upper/Lower Split", "days": [
        {"type": "upper", "muscles": ["chest", "back", "shoulders", "triceps", "biceps"]},
        {"type": "lower", "muscles": ["legs", "abs", "forearms"]},
    ]},
    3: {"name": "Push/Pull/Legs", "days": [
        {"type": "push", "muscles": ["chest", "shoulders", "triceps"]},
        {"type": "pull", "muscles": ["back", "biceps", "forearms"]},
        {"type": "legs", "muscles": ["legs", "abs"]},
    ]},
    4: {"name": "Upper/Lower × 2", "days": [
        {"type": "upper_a", "muscles": ["chest", "back", "shoulders"]},
        {"type": "lower_a", "muscles": ["legs", "abs"]},
        {"type": "upper_b", "muscles": ["shoulders", "back", "triceps", "biceps"]},
        {"type": "lower_b", "muscles": ["legs", "abs", "forearms"]},
    ]},
    5: {"name": "Bro Split", "days": [
        {"type": "chest", "muscles": ["chest"]},
        {"type": "back", "muscles": ["back"]},
        {"type": "shoulders", "muscles": ["shoulders"]},
        {"type": "legs", "muscles": ["legs"]},
        {"type": "arms_abs", "muscles": ["triceps", "biceps", "forearms", "abs"]},
    ]},
    6: {"name": "Push/Pull/Legs × 2", "days": [
        {"type": "push_a", "muscles": ["chest", "shoulders", "triceps"]},
        {"type": "pull_a", "muscles": ["back", "biceps", "forearms"]},
        {"type": "legs_a", "muscles": ["legs", "abs"]},
        {"type": "push_b", "muscles": ["chest", "shoulders", "triceps"]},
        {"type": "pull_b", "muscles": ["back", "biceps", "forearms"]},
        {"type": "legs_b", "muscles": ["legs", "abs"]},
    ]},
}

# ── Two-Muscles-Per-Day (Paired) Split Templates ────────────────────

PAIRED_SPLIT_TEMPLATES = {
    2: {"name": "Chest+Triceps / Back+Biceps", "days": [
        {"type": "chest_triceps", "muscles": ["chest", "triceps"]},
        {"type": "back_biceps", "muscles": ["back", "biceps"]},
    ]},
    3: {"name": "Chest+Triceps / Back+Biceps / Shoulders+Abs", "days": [
        {"type": "chest_triceps", "muscles": ["chest", "triceps"]},
        {"type": "back_biceps", "muscles": ["back", "biceps"]},
        {"type": "shoulders_abs", "muscles": ["shoulders", "abs"]},
    ]},
    4: {"name": "Chest+Tri / Back+Bi / Shoulders+Abs / Legs+Forearms", "days": [
        {"type": "chest_triceps", "muscles": ["chest", "triceps"]},
        {"type": "back_biceps", "muscles": ["back", "biceps"]},
        {"type": "shoulders_abs", "muscles": ["shoulders", "abs"]},
        {"type": "legs_forearms", "muscles": ["legs", "forearms"]},
    ]},
    5: {"name": "Chest+Tri / Back+Bi / Shoulders+Abs / Legs+Forearms / Arms+Abs", "days": [
        {"type": "chest_triceps", "muscles": ["chest", "triceps"]},
        {"type": "back_biceps", "muscles": ["back", "biceps"]},
        {"type": "shoulders_abs", "muscles": ["shoulders", "abs"]},
        {"type": "legs_forearms", "muscles": ["legs", "forearms"]},
        {"type": "arms_abs", "muscles": ["triceps", "biceps", "abs"]},
    ]},
    6: {"name": "Chest+Tri / Back+Bi / Shoulders+Abs / Legs / Arms / Legs+Forearms", "days": [
        {"type": "chest_triceps", "muscles": ["chest", "triceps"]},
        {"type": "back_biceps", "muscles": ["back", "biceps"]},
        {"type": "shoulders_abs", "muscles": ["shoulders", "abs"]},
        {"type": "legs_forearms", "muscles": ["legs", "forearms"]},
        {"type": "arms_abs", "muscles": ["triceps", "biceps", "abs"]},
        {"type": "legs_shoulders", "muscles": ["legs", "shoulders"]},
    ]},
}

# ── Volume Split (2x Chest, 2x Back, 1x Shoulders, 1x Legs) ─────────

VOLUME_SPLIT_TEMPLATES = {
    2: {"name": "Chest+Tri / Back+Bi (2-Day)", "days": [
        {"type": "chest_tri_1", "muscles": ["chest", "triceps"]},
        {"type": "back_bi_1", "muscles": ["back", "biceps"]},
    ]},
    3: {"name": "Chest+Tri / Back+Bi / Legs (3-Day)", "days": [
        {"type": "chest_tri_1", "muscles": ["chest", "triceps"]},
        {"type": "back_bi_1", "muscles": ["back", "biceps"]},
        {"type": "legs_v", "muscles": ["legs", "abs"]},
    ]},
    4: {"name": "2× Chest+Tri / Back+Bi / Legs (4-Day)", "days": [
        {"type": "chest_tri_1", "muscles": ["chest", "triceps"]},
        {"type": "back_bi_1", "muscles": ["back", "biceps"]},
        {"type": "chest_tri_2", "muscles": ["chest", "triceps"]},
        {"type": "legs_v", "muscles": ["legs", "abs"]},
    ]},
    5: {"name": "2× Chest / 2× Back / Legs (5-Day)", "days": [
        {"type": "chest_tri_1", "muscles": ["chest", "triceps"]},
        {"type": "back_bi_1", "muscles": ["back", "biceps"]},
        {"type": "shoulders_abs_v", "muscles": ["shoulders", "abs"]},
        {"type": "chest_tri_2", "muscles": ["chest", "triceps"]},
        {"type": "back_bi_2", "muscles": ["back", "biceps"]},
    ]},
    6: {"name": "2× Chest / 2× Back / Shoulders / Legs", "days": [
        {"type": "chest_tri_1", "muscles": ["chest", "triceps"]},
        {"type": "back_bi_1", "muscles": ["back", "biceps"]},
        {"type": "shoulders_abs_v", "muscles": ["shoulders", "abs"]},
        {"type": "chest_tri_2", "muscles": ["chest", "triceps"]},
        {"type": "back_bi_2", "muscles": ["back", "biceps"]},
        {"type": "legs_v", "muscles": ["legs", "forearms"]},
    ]},
}

# ── Goal-based adjustments ───────────────────────────────────────────

GOAL_CONFIG = {
    "weight_loss": {"exercises_per_muscle": 2, "rest_seconds": 30, "intensity": "high reps, short rest", "extra_core": True},
    "muscle_gain": {"exercises_per_muscle": 3, "rest_seconds": 90, "intensity": "moderate reps, heavy weight", "extra_core": False},
    "endurance": {"exercises_per_muscle": 2, "rest_seconds": 30, "intensity": "high reps, supersets", "extra_core": True},
    "general": {"exercises_per_muscle": 2, "rest_seconds": 60, "intensity": "balanced", "extra_core": True},
}

# ── Friendly labels ──────────────────────────────────────────────────

WORKOUT_LABELS = {
    # Standard splits
    "upper": "💪 Upper Body", "lower": "🦵 Lower Body",
    "push": "🏋️ Push Day", "pull": "🔗 Pull Day", "legs": "🦵 Leg Day",
    "upper_a": "💪 Upper A", "lower_a": "🦵 Lower A",
    "upper_b": "💪 Upper B", "lower_b": "🦵 Lower B",
    "chest": "🫁 Chest Day", "back": "🔙 Back Day",
    "shoulders": "🤷 Shoulder Day", "arms_abs": "💪🎯 Arms + Abs",
    "push_a": "🏋️ Push A", "pull_a": "🔗 Pull A", "legs_a": "🦵 Legs A",
    "push_b": "🏋️ Push B", "pull_b": "🔗 Pull B", "legs_b": "🦵 Legs B",
    # Paired splits
    "chest_triceps": "🫁💪 Chest + Triceps",
    "back_biceps": "🔙💪 Back + Biceps",
    "shoulders_abs": "🤷🎯 Shoulders + Abs",
    "legs_forearms": "🦵🦾 Legs + Forearms",
    "legs_shoulders": "🦵🤷 Legs + Shoulders",
    # Volume splits
    "chest_tri_1": "🫁💪 Chest + Triceps (Day 1)",
    "back_bi_1": "🔙💪 Back + Biceps (Day 1)",
    "chest_tri_2": "🫁💪 Chest + Triceps (Day 2)",
    "back_bi_2": "🔙💪 Back + Biceps (Day 2)",
    "shoulders_abs_v": "🤷🎯 Shoulders + Abs",
    "legs_v": "🦵 Legs",
    "rest": "😴 Rest Day",
}


def get_workout_label(workout_type):
    return WORKOUT_LABELS.get(workout_type, workout_type.replace("_", " ").title())


def generate_daily_workout(muscles, equipment_list, goal="general", difficulty="beginner"):
    """Generate a single day's workout routine."""
    config = GOAL_CONFIG.get(goal, GOAL_CONFIG["general"])
    exercises_per_muscle = config["exercises_per_muscle"]
    workout = []

    for muscle in muscles:
        available = get_exercises_by_muscle_and_equipment(muscle, equipment_list, difficulty)
        if not available:
            continue
        selected = random.sample(available, min(exercises_per_muscle, len(available)))
        for ex in selected:
            workout.append({
                "exercise_id": ex["id"],
                "name": ex["name"],
                "muscle_group": ex["muscle_group"],
                "equipment": ex["equipment"],
                "sets": ex["sets"],
                "reps": ex["reps"],
                "instructions": ex["instructions"],
                "calories_per_set": ex["calories_per_set"],
            })

    # Add core finisher for certain goals
    if config["extra_core"] and "core" not in muscles:
        core_exercises = get_exercises_by_muscle_and_equipment("core", equipment_list, difficulty)
        if core_exercises:
            finisher = random.choice(core_exercises)
            workout.append({
                "exercise_id": finisher["id"],
                "name": finisher["name"],
                "muscle_group": "core",
                "equipment": finisher["equipment"],
                "sets": finisher["sets"],
                "reps": finisher["reps"],
                "instructions": finisher["instructions"],
                "calories_per_set": finisher["calories_per_set"],
            })

    return workout


def generate_weekly_plan(user_profile, start_date=None):
    """Generate a full week of workouts and save to database."""
    if start_date is None:
        start_date = date.today()
        start_date = start_date - timedelta(days=start_date.weekday())

    days_per_week = user_profile["days_per_week"]
    equipment = user_profile["equipment"]
    goal = user_profile["fitness_goal"]
    difficulty = user_profile.get("experience", "beginner")
    split_style = user_profile.get("split_style", "standard")
    user_id = user_profile["id"]

    # Pick template set based on split style
    tmap = {"paired": PAIRED_SPLIT_TEMPLATES, "volume": VOLUME_SPLIT_TEMPLATES}
    template_set = tmap.get(split_style, SPLIT_TEMPLATES)
    template_key = min(max(days_per_week, 2), 6)
    template = template_set[template_key]

    # Distribute workout days across the week
    if days_per_week <= 3:
        workout_day_indices = [0, 2, 4][:days_per_week]
    elif days_per_week == 4:
        workout_day_indices = [0, 1, 3, 4]
    elif days_per_week == 5:
        workout_day_indices = [0, 1, 2, 3, 4]
    else:
        workout_day_indices = [0, 1, 2, 3, 4, 5]

    schedule = []
    workout_idx = 0

    for day_offset in range(7):
        current_date = start_date + timedelta(days=day_offset)

        if day_offset in workout_day_indices and workout_idx < len(template["days"]):
            day_template = template["days"][workout_idx]
            exercises = generate_daily_workout(
                muscles=day_template["muscles"],
                equipment_list=equipment, goal=goal, difficulty=difficulty,
            )
            schedule_id = save_workout_schedule(
                user_id=user_id, scheduled_date=current_date.isoformat(),
                workout_type=day_template["type"], exercises_list=exercises, is_rest_day=False,
            )
            schedule.append({
                "date": current_date, "type": day_template["type"],
                "label": get_workout_label(day_template["type"]),
                "exercises": exercises, "is_rest": False, "schedule_id": schedule_id,
            })
            workout_idx += 1
        else:
            save_workout_schedule(
                user_id=user_id, scheduled_date=current_date.isoformat(),
                workout_type="rest", exercises_list=[], is_rest_day=True,
            )
            schedule.append({
                "date": current_date, "type": "rest", "label": "😴 Rest Day",
                "exercises": [], "is_rest": True, "schedule_id": None,
            })

    return {"split_name": template["name"], "schedule": schedule}


def get_split_name(days_per_week, split_style="standard"):
    """Get the split template name for a given frequency and style."""
    key = min(max(days_per_week, 2), 6)
    tmap = {"paired": PAIRED_SPLIT_TEMPLATES, "volume": VOLUME_SPLIT_TEMPLATES}
    return tmap.get(split_style, SPLIT_TEMPLATES)[key]["name"]


def get_all_split_options(days_per_week):
    """Return all split style names for a given day count."""
    key = min(max(days_per_week, 2), 6)
    return {
        "standard": SPLIT_TEMPLATES[key]["name"],
        "paired": PAIRED_SPLIT_TEMPLATES[key]["name"],
        "volume": VOLUME_SPLIT_TEMPLATES[key]["name"],
    }
