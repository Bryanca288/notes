import streamlit as st
from datetime import date, timedelta
import calendar
import time

# Session state
if "workouts" not in st.session_state:
    st.session_state.workouts = []
    st.session_state.notes = []
    st.session_state.todos = []
    st.session_state.selected_date = date.today()
    st.session_state.timer_running = False
    st.session_state.start_time = None

# Sidebar with image
with st.sidebar:
    st.image(
        "https://images.unsplash.com/photo-1517836357463-d25dfeac3438",
        use_container_width=True
    )
    st.title("💪 Fitness Tracker")
    st.caption("Stay strong. Stay consistent.")

# Main title
st.title("🏋️ Workout Dashboard")

# Workout Timer
st.subheader("⏱ Workout Timer")

col1, col2 = st.columns(2)

with col1:
    if st.button("Start"):
        st.session_state.timer_running = True
        st.session_state.start_time = time.time()

with col2:
    if st.button("Stop"):
        st.session_state.timer_running = False

if st.session_state.timer_running:
    elapsed = int(time.time() - st.session_state.start_time)
    st.metric("Time (seconds)", elapsed)

# Add workout
st.subheader("➕ Log Workout")

with st.form("add_workout"):
    col1, col2 = st.columns(2)

    with col1:
        workout = st.selectbox(
            "Workout Type",
            ["Push", "Pull", "Leg Day", "Cardio", "Running", "Yoga"]
        )

    with col2:
        duration = st.number_input("Minutes", min_value=1)

    note = st.text_input("Workout Notes")

    if st.form_submit_button("Save"):
        st.session_state.workouts.append({
            "date": date.today(),
            "type": workout,
            "duration": duration,
            "note": note
        })
        st.rerun()

# Workout history
st.subheader("📋 Workout History")

for i, w in enumerate(st.session_state.workouts[::-1]):
    col1, col2, col3 = st.columns([3,2,1])

    with col1:
        st.caption(w["date"])
        st.write(f"{w['type']} - {w['note']}")

    with col2:
        st.write(f"{w['duration']} min")

    with col3:
        if st.button("🗑️", key=f"del{i}"):
            st.session_state.workouts.pop(len(st.session_state.workouts)-1-i)
            st.rerun()

# Notes
st.subheader("📝 Fitness Notes")

note = st.text_area("Write a note")
if st.button("Add Note") and note:
    st.session_state.notes.append(note)
    st.rerun()

for i,n in enumerate(st.session_state.notes):
    st.write(n)
    if st.button("Delete", key=f"n{i}"):
        st.session_state.notes.pop(i)
        st.rerun()

# Todo list
st.subheader("✅ Workout ToDo")

task = st.text_input("New Task")

if st.button("Add Task") and task:
    st.session_state.todos.append({"task": task, "done": False})
    st.rerun()

for i,t in enumerate(st.session_state.todos):
    col1,col2,col3 = st.columns([1,4,1])

    with col1:
        done = st.checkbox("", t["done"], key=f"todo{i}")
        st.session_state.todos[i]["done"] = done

    with col2:
        st.write(t["task"])

    with col3:
        if st.button("🗑️", key=f"d{i}"):
            st.session_state.todos.pop(i)
            st.rerun()

# Calendar
st.subheader("📅 Calendar")

cal = calendar.monthcalendar(
    st.session_state.selected_date.year,
    st.session_state.selected_date.month
)

days = ["M","T","W","T","F","S","S"]
cols = st.columns(7)
for i,d in enumerate(days):
    cols[i].caption(d)

for week in cal:
    cols = st.columns(7)
    for i,day in enumerate(week):
        if day:
            cols[i].button(str(day))

# Reset
if st.button("Reset All"):
    st.session_state.workouts = []
    st.session_state.notes = []
    st.session_state.todos = []
    st.rerun()