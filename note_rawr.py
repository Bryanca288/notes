import streamlit as st
from datetime import date, datetime, timedelta
import calendar

# Initialize session state
if 'transactions' not in st.session_state:
    st.session_state.transactions = []
    st.session_state.notes = []
    st.session_state.todos = []
    st.session_state.events = []
    st.session_state.selected_date = date.today()

# Sidebar
with st.sidebar:
    st.title("📱 Dashboard")

    tab1, tab2, tab3 = st.tabs(["📝 Notes", "✅ ToDos", "📅 Calendar"])

    # Notes Tab
    with tab1:
        with st.form("add_note", clear_on_submit=True):
            note = st.text_area("New note", placeholder="Write note...", height=68)
            if st.form_submit_button("Add") and note:
                st.session_state.notes.append({"date": date.today(), "text": note})
                st.rerun()

        for i, note in enumerate(st.session_state.notes[-5:]):  # Show last 5
            col1, col2 = st.columns([5, 1])
            with col1:
                st.caption(f"{note['date']}")
                st.write(note['text'][:30] + "..." if len(note['text']) > 30 else note['text'])
            with col2:
                if st.button("🗑️", key=f"del_note_{i}"):
                    st.session_state.notes.pop(i)
                    st.rerun()
            st.divider()

    # ToDos Tab
    with tab2:
        with st.form("add_todo", clear_on_submit=True):
            todo = st.text_input("Task", placeholder="New task...", label_visibility="collapsed")
            col1, col2 = st.columns(2)
            with col1:
                priority = st.selectbox("Prio", ["High", "Med", "Low"], label_visibility="collapsed")
            with col2:
                due = st.date_input("Due", date.today(), label_visibility="collapsed")
            if st.form_submit_button("Add") and todo:
                st.session_state.todos.append({"task": todo, "completed": False, "due": due, "priority": priority})
                st.rerun()

        for i, todo in enumerate(st.session_state.todos):
            col1, col2, col3 = st.columns([1, 4, 1])
            with col1:
                if st.checkbox("", todo["completed"], key=f"todo_{i}"):
                    st.session_state.todos[i]["completed"] = not todo["completed"]
                    st.rerun()
            with col2:
                text = f"~~{todo['task']}~~" if todo["completed"] else todo['task']
                st.caption(f"{todo['due']} | {todo['priority']}")
                st.markdown(text)
            with col3:
                if st.button("🗑️", key=f"del_todo_{i}"):
                    st.session_state.todos.pop(i)
                    st.rerun()

    # Calendar Tab
    with tab3:
        col1, col2, col3 = st.columns([1, 2, 1])
        with col1:
            if st.button("◀"):
                st.session_state.selected_date = st.session_state.selected_date.replace(day=1) - timedelta(days=1)
                st.rerun()
        with col2:
            st.caption(st.session_state.selected_date.strftime("%B %Y"))
        with col3:
            if st.button("▶"):
                st.session_state.selected_date = st.session_state.selected_date.replace(day=28) + timedelta(days=7)
                st.rerun()

        # Mini calendar
        cal = calendar.monthcalendar(st.session_state.selected_date.year, st.session_state.selected_date.month)
        days = ["M", "T", "W", "T", "F", "S", "S"]
        cols = st.columns(7)
        for i, d in enumerate(days):
            cols[i].caption(d)

        for week in cal:
            cols = st.columns(7)
            for i, day in enumerate(week):
                if day:
                    current = date(st.session_state.selected_date.year, st.session_state.selected_date.month, day)
                    has_items = any(n['date'] == current for n in st.session_state.notes) or \
                                any(t['due'] == current for t in st.session_state.todos)
                    btn_text = f"**{day}**" if has_items else str(day)
                    if cols[i].button(btn_text, key=f"cal_{day}"):
                        st.session_state.view_date = current

# Main app
st.title("💰 My Budget")

# Add transaction
with st.expander("➕ Add Transaction", expanded=True):
    col1, col2 = st.columns(2)
    with col1:
        amount = st.number_input("$", min_value=0.0, step=10.0, label_visibility="collapsed", placeholder="Amount")
        desc = st.text_input("Description", placeholder="What for?", label_visibility="collapsed")
    with col2:
        type_trans = st.radio("Type", ["💰", "💳"], horizontal=True, label_visibility="collapsed")
        cat = st.selectbox("Cat", ["Food", "Rent", "Transport", "Shop", "Other"], label_visibility="collapsed")

    if st.button("Add Transaction", use_container_width=True) and amount > 0 and desc:
        st.session_state.transactions.append({
            "date": date.today(), "desc": desc, "amount": amount,
            "type": "Income" if type_trans == "💰" else "Expense", "cat": cat
        })
        st.rerun()

# Summary
total_income = sum(t["amount"] for t in st.session_state.transactions if t["type"] == "Income")
total_expense = sum(t["amount"] for t in st.session_state.transactions if t["type"] == "Expense")
col1, col2, col3 = st.columns(3)
col1.metric("In", f"${total_income}")
col2.metric("Out", f"${total_expense}")
col3.metric("Bal", f"${total_income - total_expense}")

# Transactions
if st.session_state.transactions:
    view = st.radio("Show", ["All", "In", "Out"], horizontal=True)

    for i, t in enumerate(st.session_state.transactions[-10:]):  # Last 10
        if view == "All" or (view == "In" and t["type"] == "Income") or (view == "Out" and t["type"] == "Expense"):
            col1, col2, col3 = st.columns([3, 2, 1])
            with col1:
                st.caption(f"{t['date']} | {t['cat']}")
                st.write(t['desc'])
            with col2:
                color = "green" if t["type"] == "Income" else "red"
                st.markdown(f":{color}[${t['amount']}]")
            with col3:
                if st.button("🗑️", key=f"del_trans_{i}"):
                    st.session_state.transactions.pop(i)
                    st.rerun()
else:
    st.info("No transactions yet")

# Quick reset
if st.button("Reset All", use_container_width=True):
    st.session_state.transactions = []
    st.session_state.notes = []
    st.session_state.todos = []
    st.session_state.events = []
    st.rerun()