"""
GymBuddy — AI-Powered Workout Generator
Main Streamlit Application with Video Demos
"""
import streamlit as st
import json
from datetime import date, timedelta, datetime
from database import (
    init_db, seed_exercises, create_user, get_user,
    get_schedule_for_date, get_schedule_for_week,
    get_progress_for_schedule, log_exercise_completion,
    remove_exercise_completion, get_exercise_by_id,
    get_exercises_by_equipment, get_weekly_stats, get_all_time_stats,
)
from workout_engine import generate_weekly_plan, get_workout_label, get_split_name, get_all_split_options

st.set_page_config(page_title="GymBuddy — AI Workout Generator", page_icon="🏋️", layout="wide", initial_sidebar_state="expanded")
init_db()
seed_exercises()

# ── CSS ──────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');
* { font-family: 'Inter', sans-serif; }
.main .block-container { padding-top: 2rem; max-width: 1200px; }
.hero-title {
    font-size: 3rem; font-weight: 800;
    background: linear-gradient(135deg, #6C63FF 0%, #FF6584 50%, #43E97B 100%);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    margin-bottom: 0.25rem; line-height: 1.2;
}
.hero-sub { color: #8B8FA3; font-size: 1.1rem; margin-bottom: 2rem; }
.stat-card {
    background: linear-gradient(135deg, #1A1D29 0%, #252836 100%);
    border: 1px solid rgba(108,99,255,0.2); border-radius: 16px;
    padding: 1.5rem; text-align: center; transition: transform 0.2s, border-color 0.2s;
}
.stat-card:hover { transform: translateY(-2px); border-color: rgba(108,99,255,0.5); }
.stat-number { font-size: 2.5rem; font-weight: 800; color: #6C63FF; }
.stat-label { color: #8B8FA3; font-size: 0.85rem; text-transform: uppercase; letter-spacing: 1px; }
.cal-day {
    background: #1A1D29; border-radius: 12px; padding: 1rem;
    border: 1px solid #2A2D3A; min-height: 120px; transition: all 0.2s;
}
.cal-day:hover { border-color: #6C63FF; }
.cal-day.today { border: 2px solid #6C63FF; box-shadow: 0 0 20px rgba(108,99,255,0.15); }
.cal-day.rest { opacity: 0.6; }
.cal-day-name { font-size: 0.75rem; color: #8B8FA3; text-transform: uppercase; letter-spacing: 1px; }
.cal-day-date { font-size: 1.5rem; font-weight: 700; color: #FAFAFA; }
.cal-workout-type { font-size: 0.85rem; color: #6C63FF; font-weight: 600; margin-top: 0.5rem; }
.exercise-card {
    background: linear-gradient(135deg, #1A1D29, #1E2130);
    border: 1px solid #2A2D3A; border-radius: 12px;
    padding: 1.25rem; margin-bottom: 0.75rem; transition: all 0.2s;
}
.exercise-card:hover { border-color: #6C63FF; transform: translateX(4px); }
.exercise-card.completed { border-left: 4px solid #43E97B; background: linear-gradient(135deg,#1A2920,#1E2130); }
.ex-name { font-size: 1.1rem; font-weight: 600; color: #FAFAFA; }
.ex-detail { font-size: 0.85rem; color: #8B8FA3; }
.ex-badge {
    display: inline-block; padding: 0.2rem 0.6rem; border-radius: 20px;
    font-size: 0.7rem; font-weight: 600; text-transform: uppercase;
    background: rgba(108,99,255,0.15); color: #6C63FF; margin-right: 0.4rem;
}
.ex-badge.muscle { background: rgba(255,101,132,0.15); color: #FF6584; }
.ex-badge.diff-beginner { background: rgba(67,233,123,0.15); color: #43E97B; }
.ex-badge.diff-intermediate { background: rgba(255,193,7,0.15); color: #FFC107; }
.ex-badge.diff-advanced { background: rgba(255,61,87,0.15); color: #FF3D57; }
.progress-bar-bg { background: #2A2D3A; border-radius: 10px; height: 12px; overflow: hidden; }
.progress-bar-fill {
    height: 100%; border-radius: 10px;
    background: linear-gradient(90deg, #6C63FF, #43E97B); transition: width 0.5s ease;
}
.step-indicator { display: flex; justify-content: center; gap: 0.5rem; margin: 1.5rem 0; }
.step-dot { width: 12px; height: 12px; border-radius: 50%; background: #2A2D3A; transition: all 0.3s; }
.step-dot.active { background: #6C63FF; transform: scale(1.3); }
.step-dot.done { background: #43E97B; }
.video-container {
    position: relative; width: 100%; padding-bottom: 56.25%;
    border-radius: 12px; overflow: hidden; margin: 0.75rem 0;
    border: 1px solid #2A2D3A;
}
.video-container iframe {
    position: absolute; top: 0; left: 0; width: 100%; height: 100%; border: none;
}
section[data-testid="stSidebar"] { background: #13151F; }
</style>
""", unsafe_allow_html=True)

# ── Session State ────────────────────────────────────────────────────
defaults = {
    "page": "onboarding", "onboarding_step": 1, "username": "",
    "fitness_goal": "general", "experience": "beginner", "split_style": "standard",
    "days_per_week": 3, "session_minutes": 45,
    "equipment": [], "current_week_start": None, "user_profile": None,
}
for k, v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v

def go_to(page):
    st.session_state.page = page

def get_week_start(d=None):
    d = d or date.today()
    return d - timedelta(days=d.weekday())

EQUIPMENT_OPTIONS = {
    "bodyweight": ("🏃", "Bodyweight", "No equipment needed"),
    "dumbbells": ("🏋️", "Dumbbells", "Dumbbell exercises"),
    "barbell": ("🏗️", "Barbell", "Barbell & rack"),
    "cable": ("🔗", "Cables", "Cable machines"),
    "machine": ("⚙️", "Machines", "Gym machines"),
}
GOAL_OPTIONS = {
    "weight_loss": ("🔥", "Weight Loss", "Burn fat, get lean"),
    "muscle_gain": ("💪", "Muscle Gain", "Build size & strength"),
    "endurance": ("🏃", "Endurance", "Stamina & conditioning"),
    "general": ("⚖️", "General Fitness", "Overall health"),
}
EXPERIENCE_OPTIONS = {
    "beginner": ("🌱", "Beginner", "New to fitness (0-6 months)"),
    "intermediate": ("🌿", "Intermediate", "Regular training (6-24 months)"),
    "advanced": ("🌳", "Advanced", "Experienced lifter (2+ years)"),
}
DAY_NAMES = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]

def render_video_embed(video_url, key_prefix=""):
    """Render a YouTube embed or video player."""
    if not video_url:
        return
    if "youtube.com/embed" in video_url:
        st.markdown(f'''<div class="video-container">
            <iframe src="{video_url}" allowfullscreen loading="lazy"></iframe>
        </div>''', unsafe_allow_html=True)
    elif "youtube.com/watch" in video_url or "youtu.be" in video_url:
        st.video(video_url)
    else:
        st.video(video_url)

def get_diff_badge_class(difficulty):
    return f"diff-{difficulty}" if difficulty in ("beginner","intermediate","advanced") else ""


# ══════════════════════════════════════════════════════════════════════
#  ONBOARDING (6 steps — added experience level + split style)
# ══════════════════════════════════════════════════════════════════════
def render_onboarding():
    step = st.session_state.onboarding_step
    total_steps = 6
    dots = ""
    for i in range(1, total_steps + 1):
        cls = "done" if i < step else ("active" if i == step else "")
        dots += f'<div class="step-dot {cls}"></div>'
    st.markdown(f'<div class="step-indicator">{dots}</div>', unsafe_allow_html=True)

    if step == 1:
        st.markdown('<div class="hero-title">Welcome to GymBuddy</div>', unsafe_allow_html=True)
        st.markdown('<div class="hero-sub">Your AI-powered personal trainer. Let\'s set up your profile in 60 seconds.</div>', unsafe_allow_html=True)
        username = st.text_input("Choose a username", value=st.session_state.username, placeholder="e.g. fitness_hero")
        if st.button("Get Started →", type="primary", use_container_width=True):
            if username.strip():
                st.session_state.username = username.strip()
                existing = get_user(username.strip())
                if existing:
                    st.session_state.user_profile = existing
                    st.session_state.equipment = existing["equipment"]
                    st.session_state.fitness_goal = existing["fitness_goal"]
                    st.session_state.experience = existing.get("experience", "beginner")
                    st.session_state.days_per_week = existing["days_per_week"]
                    st.session_state.page = "dashboard"
                    st.rerun()
                st.session_state.onboarding_step = 2
                st.rerun()
            else:
                st.error("Please enter a username")

    elif step == 2:
        st.markdown("### 🎯 What's your fitness goal?")
        cols = st.columns(2)
        for i, (key, (icon, label, desc)) in enumerate(GOAL_OPTIONS.items()):
            with cols[i % 2]:
                selected = st.session_state.fitness_goal == key
                if st.button(f"{icon} {label}\n{desc}", key=f"goal_{key}", type="primary" if selected else "secondary", use_container_width=True):
                    st.session_state.fitness_goal = key; st.rerun()
        st.divider()
        c1, c2 = st.columns(2)
        with c1:
            if st.button("← Back", use_container_width=True): st.session_state.onboarding_step = 1; st.rerun()
        with c2:
            if st.button("Next →", type="primary", use_container_width=True): st.session_state.onboarding_step = 3; st.rerun()

    elif step == 3:
        st.markdown("### 📊 What's your experience level?")
        st.caption("This determines the difficulty of exercises in your plan.")
        cols = st.columns(3)
        for i, (key, (icon, label, desc)) in enumerate(EXPERIENCE_OPTIONS.items()):
            with cols[i]:
                selected = st.session_state.experience == key
                if st.button(f"{icon} {label}\n{desc}", key=f"exp_{key}", type="primary" if selected else "secondary", use_container_width=True):
                    st.session_state.experience = key; st.rerun()
        st.divider()
        c1, c2 = st.columns(2)
        with c1:
            if st.button("← Back", use_container_width=True, key="exp_back"): st.session_state.onboarding_step = 2; st.rerun()
        with c2:
            if st.button("Next →", type="primary", use_container_width=True, key="exp_next"): st.session_state.onboarding_step = 4; st.rerun()

    elif step == 4:
        st.markdown("### 🏋️ Select Your Equipment")
        st.caption("Choose everything you have access to. Bodyweight is always included.")
        cols = st.columns(3)
        current_equip = set(st.session_state.equipment)
        for i, (key, (icon, label, desc)) in enumerate(EQUIPMENT_OPTIONS.items()):
            with cols[i % 3]:
                is_selected = key in current_equip
                if st.checkbox(f"{icon} {label}", value=is_selected, key=f"equip_{key}"):
                    current_equip.add(key)
                else:
                    current_equip.discard(key)
        st.session_state.equipment = list(current_equip)
        if "bodyweight" not in st.session_state.equipment:
            st.session_state.equipment.append("bodyweight")
        st.divider()
        c1, c2 = st.columns(2)
        with c1:
            if st.button("← Back", use_container_width=True, key="eq_back"): st.session_state.onboarding_step = 3; st.rerun()
        with c2:
            if st.button("Next →", type="primary", use_container_width=True, key="eq_next"): st.session_state.onboarding_step = 5; st.rerun()

    elif step == 5:
        st.markdown("### 🔀 Choose Your Split Style")
        st.caption("How do you want your muscles grouped each training day?")
        days = st.slider("How many days per week can you train?", 2, 6, st.session_state.days_per_week)
        st.session_state.days_per_week = days

        split_opts = get_all_split_options(days)
        st.markdown("")
        col1, col2, col3 = st.columns(3)
        with col1:
            is_std = st.session_state.split_style == "standard"
            if st.button(
                f"📋 Standard\n{split_opts['standard']}",
                key="split_standard",
                type="primary" if is_std else "secondary",
                use_container_width=True,
            ):
                st.session_state.split_style = "standard"; st.rerun()
        with col2:
            is_paired = st.session_state.split_style == "paired"
            if st.button(
                f"🔗 Two Muscles/Day\n{split_opts['paired']}",
                key="split_paired",
                type="primary" if is_paired else "secondary",
                use_container_width=True,
            ):
                st.session_state.split_style = "paired"; st.rerun()
        with col3:
            is_vol = st.session_state.split_style == "volume"
            if st.button(
                f"🔥 Volume Split\n{split_opts['volume']}",
                key="split_volume",
                type="primary" if is_vol else "secondary",
                use_container_width=True,
            ):
                st.session_state.split_style = "volume"; st.rerun()

        # Show preview of what each day looks like
        from workout_engine import SPLIT_TEMPLATES, PAIRED_SPLIT_TEMPLATES, VOLUME_SPLIT_TEMPLATES
        tmap = {"paired": PAIRED_SPLIT_TEMPLATES, "volume": VOLUME_SPLIT_TEMPLATES}
        active_set = tmap.get(st.session_state.split_style, SPLIT_TEMPLATES)
        key = min(max(days, 2), 6)
        preview = active_set[key]
        st.markdown(f"**Preview — {preview['name']}:**")
        for i, d in enumerate(preview["days"]):
            muscles_str = " + ".join(m.title() for m in d["muscles"])
            st.markdown(f"- **Day {i+1}:** {get_workout_label(d['type'])} — *{muscles_str}*")

        st.divider()
        c1, c2 = st.columns(2)
        with c1:
            if st.button("← Back", use_container_width=True, key="split_back"): st.session_state.onboarding_step = 4; st.rerun()
        with c2:
            if st.button("Next →", type="primary", use_container_width=True, key="split_next"): st.session_state.onboarding_step = 6; st.rerun()

    elif step == 6:
        st.markdown("### ⏱️ Session Duration")
        minutes = st.slider("Session duration (minutes)", 20, 90, st.session_state.session_minutes, step=5)
        st.session_state.session_minutes = minutes
        split_name = get_split_name(st.session_state.days_per_week, st.session_state.split_style)
        st.info(f"📋 Your plan: **{split_name}** · {st.session_state.days_per_week}x/week · {minutes} min sessions")
        st.divider()
        c1, c2 = st.columns(2)
        with c1:
            if st.button("← Back", use_container_width=True, key="sched_back"): st.session_state.onboarding_step = 5; st.rerun()
        with c2:
            if st.button("🚀 Generate My Plan", type="primary", use_container_width=True):
                with st.spinner("Creating your personalized workout plan..."):
                    create_user(st.session_state.username, st.session_state.fitness_goal,
                                st.session_state.experience, st.session_state.days_per_week,
                                st.session_state.session_minutes, st.session_state.equipment,
                                st.session_state.split_style)
                    profile = get_user(st.session_state.username)
                    st.session_state.user_profile = profile
                    week_start = get_week_start()
                    st.session_state.current_week_start = week_start
                    generate_weekly_plan(profile, week_start)
                    st.session_state.page = "dashboard"
                    st.rerun()


# ══════════════════════════════════════════════════════════════════════
#  SIDEBAR
# ══════════════════════════════════════════════════════════════════════
def render_sidebar():
    with st.sidebar:
        profile = st.session_state.user_profile
        st.markdown(f"### 👤 {profile['username']}")
        goal_info = GOAL_OPTIONS.get(profile["fitness_goal"], ("", "", ""))
        exp_info = EXPERIENCE_OPTIONS.get(profile.get("experience","beginner"), ("","",""))
        split_labels = {"paired": "🔗 Paired", "volume": "🔥 Volume", "standard": "📋 Standard"}
        split_label = split_labels.get(profile.get("split_style", "standard"), "📋 Standard")
        st.caption(f"{goal_info[0]} {goal_info[1]} · {exp_info[0]} {exp_info[1]} · {profile['days_per_week']}x/week")
        st.caption(f"{split_label} split")
        equip_str = ", ".join(EQUIPMENT_OPTIONS.get(e, ("", e, ""))[1] for e in profile["equipment"])
        st.caption(f"🏋️ {equip_str}")
        st.divider()
        for page_key, label in [("dashboard","📊 Dashboard"),("library","📚 Exercise Library"),("stats","📈 Progress Stats")]:
            if st.button(label, use_container_width=True, type="primary" if st.session_state.page == page_key else "secondary"):
                go_to(page_key); st.rerun()
        st.divider()
        if st.button("🔄 Regenerate This Week", use_container_width=True):
            week_start = st.session_state.current_week_start or get_week_start()
            generate_weekly_plan(profile, week_start); st.rerun()
        if st.button("🚪 Switch Profile", use_container_width=True):
            for k in defaults: st.session_state[k] = defaults[k]
            st.rerun()


# ══════════════════════════════════════════════════════════════════════
#  DASHBOARD
# ══════════════════════════════════════════════════════════════════════
def render_dashboard():
    profile = st.session_state.user_profile
    week_start = st.session_state.current_week_start or get_week_start()
    st.session_state.current_week_start = week_start

    c1, c2, c3 = st.columns([1, 3, 1])
    with c1:
        if st.button("← Prev Week"):
            st.session_state.current_week_start = week_start - timedelta(days=7); st.rerun()
    with c2:
        week_end = week_start + timedelta(days=6)
        st.markdown(f"<h3 style='text-align:center'>📅 {week_start.strftime('%b %d')} — {week_end.strftime('%b %d, %Y')}</h3>", unsafe_allow_html=True)
    with c3:
        if st.button("Next Week →"):
            new_start = week_start + timedelta(days=7)
            st.session_state.current_week_start = new_start
            if not get_schedule_for_week(profile["id"], new_start):
                generate_weekly_plan(profile, new_start)
            st.rerun()

    # Calendar grid
    schedule = get_schedule_for_week(profile["id"], week_start)
    schedule_by_date = {s["scheduled_date"]: s for s in schedule}
    cols = st.columns(7)
    today = date.today()
    for i, col in enumerate(cols):
        d = week_start + timedelta(days=i)
        sched = schedule_by_date.get(d.isoformat())
        is_today = d == today
        is_rest = sched and sched.get("is_rest_day")
        with col:
            cls = "today" if is_today else ("rest" if is_rest else "")
            h = f'<div class="cal-day {cls}"><div class="cal-day-name">{DAY_NAMES[i]}</div><div class="cal-day-date">{d.day}</div>'
            if sched and not is_rest:
                label = get_workout_label(sched["workout_type"])
                exs = sched.get("exercises_json", [])
                total = len(exs)
                progress = get_progress_for_schedule(profile["id"], sched["id"])
                done = len([p for p in progress if p["completed"]])
                h += f'<div class="cal-workout-type">{label}</div>'
                if total > 0:
                    pct = int(done / total * 100)
                    h += f'<div class="progress-bar-bg"><div class="progress-bar-fill" style="width:{pct}%"></div></div>'
                    h += f'<div class="ex-detail">{done}/{total} done</div>'
            elif is_rest:
                h += '<div class="cal-workout-type">😴 Rest</div>'
            else:
                h += '<div class="ex-detail">No plan</div>'
            h += '</div>'
            st.markdown(h, unsafe_allow_html=True)

    st.divider()

    # Today's workout
    today_sched = schedule_by_date.get(today.isoformat()) or get_schedule_for_date(profile["id"], today)
    if today_sched and not today_sched.get("is_rest_day"):
        label = get_workout_label(today_sched["workout_type"])
        st.markdown(f"## 🔥 Today's Workout: {label}")
        exercises = today_sched.get("exercises_json", [])
        progress = get_progress_for_schedule(profile["id"], today_sched["id"])
        completed_ids = {p["exercise_id"] for p in progress if p["completed"]}
        total = len(exercises)
        done_count = len(completed_ids)
        if total > 0:
            pct = int(done_count / total * 100)
            st.markdown(f'<div style="display:flex;align-items:center;gap:1rem;margin-bottom:1rem"><div style="flex:1"><div class="progress-bar-bg"><div class="progress-bar-fill" style="width:{pct}%"></div></div></div><div style="font-weight:700;color:#6C63FF">{pct}%</div></div>', unsafe_allow_html=True)

        for idx, ex in enumerate(exercises):
            ex_id = ex["exercise_id"]
            is_done = ex_id in completed_ids
            card_cls = "completed" if is_done else ""
            diff = ex.get("difficulty", "beginner")
            # Fetch full exercise data for video URL
            full_ex = get_exercise_by_id(ex_id)
            video_url = full_ex.get("video_url") if full_ex else None

            st.markdown(f"""<div class="exercise-card {card_cls}">
                <div class="ex-name">{"✅" if is_done else "⬜"} {ex["name"]}</div>
                <div style="margin:0.4rem 0">
                    <span class="ex-badge muscle">{ex["muscle_group"]}</span>
                    <span class="ex-badge">{ex["equipment"]}</span>
                </div>
                <div class="ex-detail">{ex["sets"]} sets × {ex["reps"]} reps</div>
                <div class="ex-detail" style="margin-top:0.3rem;font-style:italic">{ex.get("instructions","")}</div>
            </div>""", unsafe_allow_html=True)

            col_a, col_b, col_c = st.columns([2, 1, 1])
            with col_a:
                if video_url:
                    with st.expander(f"🎬 Watch Demo — {ex['name']}", expanded=False):
                        render_video_embed(video_url, key_prefix=f"dash_{idx}")
            with col_c:
                if is_done:
                    if st.button("↩️ Undo", key=f"undo_{idx}_{ex_id}"):
                        remove_exercise_completion(profile["id"], today_sched["id"], ex_id); st.rerun()
                else:
                    if st.button("✅ Complete", key=f"done_{idx}_{ex_id}", type="primary"):
                        log_exercise_completion(profile["id"], today_sched["id"], ex_id, ex["sets"]); st.rerun()
    elif today_sched and today_sched.get("is_rest_day"):
        st.markdown("## 😴 Rest Day")
        st.markdown("Recovery is just as important as training. Stay hydrated and get good sleep!")
    else:
        st.info("No workout scheduled for today. Navigate to a week with workouts or generate a new plan.")


# ══════════════════════════════════════════════════════════════════════
#  EXERCISE LIBRARY
# ══════════════════════════════════════════════════════════════════════
def render_library():
    profile = st.session_state.user_profile
    st.markdown('<div class="hero-title">Exercise Library</div>', unsafe_allow_html=True)
    st.markdown('<div class="hero-sub">All exercises available with your equipment & experience level. Click any exercise to watch the video demo.</div>', unsafe_allow_html=True)

    diff_filter = st.selectbox("Filter by difficulty", ["All"] + list(EXPERIENCE_OPTIONS.keys()), index=0)
    experience = profile.get("experience", "beginner")
    exercises = get_exercises_by_equipment(profile["equipment"], experience)
    if diff_filter != "All":
        exercises = [e for e in exercises if e["difficulty"] == diff_filter]
    if not exercises:
        st.warning("No exercises found."); return

    muscle_groups = {}
    for ex in exercises:
        muscle_groups.setdefault(ex["muscle_group"], []).append(ex)

    MUSCLE_ICONS = {
        "chest": "🫁", "back": "🔙", "legs": "🦵", "shoulders": "🤷",
        "triceps": "💪", "biceps": "💪", "abs": "🎯", "forearms": "🦾",
    }
    for mg, exs in sorted(muscle_groups.items()):
        icon = MUSCLE_ICONS.get(mg, "💪")
        with st.expander(f"{icon} {mg.title()} ({len(exs)} exercises)", expanded=False):
            for ex in exs:
                diff_cls = get_diff_badge_class(ex["difficulty"])
                target = ex.get("target_area", "")
                target_badge = f'<span class="ex-badge muscle">{target}</span>' if target else ""
                st.markdown(f"""<div class="exercise-card">
                    <div class="ex-name">{ex["name"]}</div>
                    <div style="margin:0.4rem 0">
                        <span class="ex-badge">{ex["equipment"]}</span>
                        <span class="ex-badge {diff_cls}">{ex["difficulty"]}</span>
                        {target_badge}
                    </div>
                    <div class="ex-detail">{ex["sets"]} sets × {ex["reps"]} reps · ~{ex["calories_per_set"]} cal/set</div>
                    <div class="ex-detail" style="margin-top:0.3rem">{ex.get("instructions","")}</div>
                </div>""", unsafe_allow_html=True)
                if ex.get("video_url"):
                    with st.expander(f"🎬 Watch Demo", expanded=False):
                        render_video_embed(ex["video_url"], key_prefix=f"lib_{ex['id']}")


# ══════════════════════════════════════════════════════════════════════
#  STATS
# ══════════════════════════════════════════════════════════════════════
def render_stats():
    profile = st.session_state.user_profile
    st.markdown('<div class="hero-title">Progress Stats</div>', unsafe_allow_html=True)
    all_stats = get_all_time_stats(profile["id"])
    cols = st.columns(4)
    for col, (num, label) in zip(cols, [
        (all_stats.get("total_workout_days",0), "Workouts Planned"),
        (all_stats.get("days_with_progress",0), "Days Completed"),
        (all_stats.get("total_exercises_done",0), "Exercises Done"),
        (all_stats.get("total_sets",0), "Total Sets"),
    ]):
        with col:
            st.markdown(f'<div class="stat-card"><div class="stat-number">{num}</div><div class="stat-label">{label}</div></div>', unsafe_allow_html=True)
    st.divider()
    week_start = st.session_state.current_week_start or get_week_start()
    weekly = get_weekly_stats(profile["id"], week_start)
    st.markdown("### 📊 This Week")
    c1, c2, c3 = st.columns(3)
    with c1: st.metric("Workouts Scheduled", weekly.get("workouts_scheduled", 0))
    with c2: st.metric("Days Active", weekly.get("workouts_with_progress", 0))
    with c3: st.metric("Exercises Completed", weekly.get("exercises_completed", 0))


# ══════════════════════════════════════════════════════════════════════
#  ROUTER
# ══════════════════════════════════════════════════════════════════════
if st.session_state.page == "onboarding":
    render_onboarding()
else:
    if st.session_state.user_profile is None:
        st.session_state.page = "onboarding"; st.rerun()
    render_sidebar()
    {"dashboard": render_dashboard, "library": render_library, "stats": render_stats}.get(st.session_state.page, render_dashboard)()
