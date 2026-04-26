"""
GymBuddy — Database Layer
"""
import sqlite3, json, os
from datetime import datetime, date, timedelta
from contextlib import contextmanager

DB_PATH = os.environ.get("DB_PATH", os.path.join(os.path.dirname(__file__), "exercises.db"))

@contextmanager
def get_db():
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL")
    conn.execute("PRAGMA foreign_keys=ON")
    try:
        yield conn
    finally:
        conn.close()

def init_db():
    with get_db() as conn:
        conn.executescript("""
            CREATE TABLE IF NOT EXISTS exercises (
                id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL,
                muscle_group TEXT NOT NULL, target_area TEXT DEFAULT '',
                equipment TEXT NOT NULL,
                difficulty TEXT DEFAULT 'beginner', sets INTEGER DEFAULT 3,
                reps TEXT DEFAULT '10-12', video_url TEXT, gif_url TEXT,
                instructions TEXT, calories_per_set REAL DEFAULT 5.0
            );
            CREATE TABLE IF NOT EXISTS user_profiles (
                id INTEGER PRIMARY KEY AUTOINCREMENT, username TEXT UNIQUE NOT NULL,
                fitness_goal TEXT NOT NULL, experience TEXT DEFAULT 'beginner',
                days_per_week INTEGER DEFAULT 3, session_minutes INTEGER DEFAULT 45,
                equipment TEXT NOT NULL, split_style TEXT DEFAULT 'standard',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );
            CREATE TABLE IF NOT EXISTS workout_schedule (
                id INTEGER PRIMARY KEY AUTOINCREMENT, user_id INTEGER NOT NULL,
                scheduled_date DATE NOT NULL, workout_type TEXT NOT NULL,
                exercises_json TEXT NOT NULL, is_rest_day BOOLEAN DEFAULT 0,
                FOREIGN KEY (user_id) REFERENCES user_profiles(id)
            );
            CREATE TABLE IF NOT EXISTS progress_log (
                id INTEGER PRIMARY KEY AUTOINCREMENT, user_id INTEGER NOT NULL,
                schedule_id INTEGER NOT NULL, exercise_id INTEGER NOT NULL,
                completed BOOLEAN DEFAULT 0, sets_done INTEGER DEFAULT 0,
                reps_done TEXT, weight_used REAL, notes TEXT, completed_at TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES user_profiles(id),
                FOREIGN KEY (schedule_id) REFERENCES workout_schedule(id),
                FOREIGN KEY (exercise_id) REFERENCES exercises(id)
            );
        """)
        # Migration: add split_style column if missing (existing DBs)
        try:
            conn.execute("ALTER TABLE user_profiles ADD COLUMN split_style TEXT DEFAULT 'standard'")
        except Exception:
            pass  # column already exists
        conn.commit()

# Video URL builder
V = "https://v2.exercisedb.io/image"

def seed_exercises():
    from exercise_data import EXERCISES
    with get_db() as conn:
        if conn.execute("SELECT COUNT(*) FROM exercises").fetchone()[0] > 0:
            return
        conn.executemany("""INSERT INTO exercises
            (name,muscle_group,target_area,equipment,difficulty,sets,reps,video_url,gif_url,instructions,calories_per_set)
            VALUES (?,?,?,?,?,?,?,?,?,?,?)""", EXERCISES)
        conn.commit()



# ── Difficulty levels that each experience tier can access ────────────
DIFFICULTY_ACCESS = {
    "beginner": ("beginner",),
    "intermediate": ("beginner", "intermediate"),
    "advanced": ("beginner", "intermediate", "advanced"),
}

def create_user(username, fitness_goal, experience, days_per_week, session_minutes, equipment_list, split_style="standard"):
    equipment_json = json.dumps(equipment_list)
    with get_db() as conn:
        existing = conn.execute("SELECT id FROM user_profiles WHERE username = ?", (username,)).fetchone()
        if existing:
            conn.execute("UPDATE user_profiles SET fitness_goal=?, experience=?, days_per_week=?, session_minutes=?, equipment=?, split_style=? WHERE username=?",
                         (fitness_goal, experience, days_per_week, session_minutes, equipment_json, split_style, username))
            user_id = existing["id"]
        else:
            cursor = conn.execute("INSERT INTO user_profiles (username,fitness_goal,experience,days_per_week,session_minutes,equipment,split_style) VALUES (?,?,?,?,?,?,?)",
                                  (username, fitness_goal, experience, days_per_week, session_minutes, equipment_json, split_style))
            user_id = cursor.lastrowid
        conn.commit()
        return user_id

def get_user(username):
    with get_db() as conn:
        row = conn.execute("SELECT * FROM user_profiles WHERE username = ?", (username,)).fetchone()
        if row:
            user = dict(row)
            user["equipment"] = json.loads(user["equipment"])
            return user
        return None

def get_exercises_by_equipment(equipment_list, difficulty="beginner"):
    allowed = DIFFICULTY_ACCESS.get(difficulty, ("beginner",))
    with get_db() as conn:
        equip_set = set(equipment_list) | {"bodyweight"}
        eph = ",".join("?" for _ in equip_set)
        dph = ",".join("?" for _ in allowed)
        rows = conn.execute(
            f"SELECT * FROM exercises WHERE equipment IN ({eph}) AND difficulty IN ({dph}) ORDER BY muscle_group, name",
            (*equip_set, *allowed)).fetchall()
        return [dict(r) for r in rows]

def get_exercises_by_muscle_and_equipment(muscle_group, equipment_list, difficulty="beginner"):
    allowed = DIFFICULTY_ACCESS.get(difficulty, ("beginner",))
    with get_db() as conn:
        equip_set = set(equipment_list) | {"bodyweight"}
        eph = ",".join("?" for _ in equip_set)
        dph = ",".join("?" for _ in allowed)
        rows = conn.execute(
            f"SELECT * FROM exercises WHERE muscle_group = ? AND equipment IN ({eph}) AND difficulty IN ({dph}) ORDER BY name",
            (muscle_group, *equip_set, *allowed)).fetchall()
        return [dict(r) for r in rows]

def save_workout_schedule(user_id, scheduled_date, workout_type, exercises_list, is_rest_day=False):
    with get_db() as conn:
        conn.execute("DELETE FROM workout_schedule WHERE user_id = ? AND scheduled_date = ?", (user_id, scheduled_date))
        cursor = conn.execute("INSERT INTO workout_schedule (user_id,scheduled_date,workout_type,exercises_json,is_rest_day) VALUES (?,?,?,?,?)",
                              (user_id, scheduled_date, workout_type, json.dumps(exercises_list), is_rest_day))
        conn.commit()
        return cursor.lastrowid

def get_schedule_for_week(user_id, start_date):
    end_date = start_date + timedelta(days=6)
    with get_db() as conn:
        rows = conn.execute("SELECT * FROM workout_schedule WHERE user_id = ? AND scheduled_date BETWEEN ? AND ? ORDER BY scheduled_date",
                            (user_id, start_date.isoformat(), end_date.isoformat())).fetchall()
        result = []
        for r in rows:
            s = dict(r); s["exercises_json"] = json.loads(s["exercises_json"]); result.append(s)
        return result

def get_schedule_for_date(user_id, target_date):
    with get_db() as conn:
        row = conn.execute("SELECT * FROM workout_schedule WHERE user_id = ? AND scheduled_date = ?",
                           (user_id, target_date.isoformat())).fetchone()
        if row:
            s = dict(row); s["exercises_json"] = json.loads(s["exercises_json"]); return s
        return None

def log_exercise_completion(user_id, schedule_id, exercise_id, sets_done, reps_done=None, weight_used=None, notes=None):
    with get_db() as conn:
        existing = conn.execute("SELECT id FROM progress_log WHERE user_id=? AND schedule_id=? AND exercise_id=?",
                                (user_id, schedule_id, exercise_id)).fetchone()
        now = datetime.now().isoformat()
        if existing:
            conn.execute("UPDATE progress_log SET completed=1, sets_done=?, reps_done=?, weight_used=?, notes=?, completed_at=? WHERE id=?",
                         (sets_done, reps_done, weight_used, notes, now, existing["id"]))
        else:
            conn.execute("INSERT INTO progress_log (user_id,schedule_id,exercise_id,completed,sets_done,reps_done,weight_used,notes,completed_at) VALUES (?,?,?,1,?,?,?,?,?)",
                         (user_id, schedule_id, exercise_id, sets_done, reps_done, weight_used, notes, now))
        conn.commit()

def remove_exercise_completion(user_id, schedule_id, exercise_id):
    with get_db() as conn:
        conn.execute("DELETE FROM progress_log WHERE user_id=? AND schedule_id=? AND exercise_id=?", (user_id, schedule_id, exercise_id))
        conn.commit()

def get_progress_for_schedule(user_id, schedule_id):
    with get_db() as conn:
        return [dict(r) for r in conn.execute("SELECT * FROM progress_log WHERE user_id = ? AND schedule_id = ?", (user_id, schedule_id)).fetchall()]

def get_weekly_stats(user_id, start_date):
    end_date = start_date + timedelta(days=6)
    with get_db() as conn:
        stats = conn.execute("""
            SELECT COUNT(DISTINCT ws.scheduled_date) as workouts_scheduled,
                   COUNT(DISTINCT CASE WHEN pl.completed=1 THEN ws.scheduled_date END) as workouts_with_progress,
                   COUNT(CASE WHEN pl.completed=1 THEN 1 END) as exercises_completed,
                   COALESCE(SUM(CASE WHEN pl.completed=1 THEN pl.sets_done END),0) as total_sets
            FROM workout_schedule ws LEFT JOIN progress_log pl ON ws.id=pl.schedule_id AND pl.user_id=ws.user_id
            WHERE ws.user_id=? AND ws.scheduled_date BETWEEN ? AND ? AND ws.is_rest_day=0
        """, (user_id, start_date.isoformat(), end_date.isoformat())).fetchone()
        return dict(stats) if stats else {}

def get_all_time_stats(user_id):
    with get_db() as conn:
        stats = conn.execute("""
            SELECT COUNT(DISTINCT ws.scheduled_date) as total_workout_days,
                   COUNT(CASE WHEN pl.completed=1 THEN 1 END) as total_exercises_done,
                   COALESCE(SUM(CASE WHEN pl.completed=1 THEN pl.sets_done END),0) as total_sets,
                   COUNT(DISTINCT CASE WHEN pl.completed=1 THEN ws.scheduled_date END) as days_with_progress
            FROM workout_schedule ws LEFT JOIN progress_log pl ON ws.id=pl.schedule_id AND pl.user_id=ws.user_id
            WHERE ws.user_id=? AND ws.is_rest_day=0
        """, (user_id,)).fetchone()
        return dict(stats) if stats else {}

def get_exercise_by_id(exercise_id):
    with get_db() as conn:
        row = conn.execute("SELECT * FROM exercises WHERE id = ?", (exercise_id,)).fetchone()
        return dict(row) if row else None
