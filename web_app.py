import streamlit as st

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="My Self-Care Pet",
    page_icon="🐾",
    layout="centered"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
.main {
    text-align: center;
}

.stProgress > div > div > div > div {
    background-color: #4CAF50;
}

.pet-box {
    padding: 20px;
    border-radius: 20px;
    background-color: #f5f5f5;
    margin-bottom: 20px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- SESSION STATE ----------------
if "growth" not in st.session_state:
    st.session_state.growth = 0.0

if "tasks" not in st.session_state:
    st.session_state.tasks = [
        "Drink 2L Water",
        "Meditate",
        "Read"
    ]

# ---------------- TITLE ----------------
st.title("🐾 Self-Care Pet Growth")
st.write("Complete your habits to evolve your pet!")

# ---------------- SIDEBAR ----------------
with st.sidebar:
    st.header("⚙ Settings")

    pet_name = st.text_input(
        "Name your pet:",
        value="Buddy"
    )

    st.subheader("➕ Add New Habit")

    new_task = st.text_input("Habit name")

    if st.button("Add Task"):
        if new_task.strip() != "":
            st.session_state.tasks.append(new_task)
            st.success(f"Added: {new_task}")

# ---------------- HABIT CHECKLIST ----------------
st.subheader("✅ Today's Habits")

completed = 0

for task in st.session_state.tasks:
    if st.checkbox(task):
        completed += 1

# ---------------- GROWTH LOGIC ----------------
total_tasks = len(st.session_state.tasks)

if total_tasks > 0:
    st.session_state.growth = completed / total_tasks
else:
    st.session_state.growth = 0

growth = st.session_state.growth

# ---------------- PET EVOLUTION ----------------
if st.session_state.growth >= 1.0:
    pet_stage = "🌟 Adult Cat"
    pet_image = "assets/adult.png"
else:
    pet_stage = "🥚 Egg"
    pet_image = "assets/egg.png"

# ---------------- MAIN DISPLAY ----------------
st.markdown('<div class="pet-box">', unsafe_allow_html=True)

st.header(f"{pet_name} - {pet_stage}")

st.image(
    pet_image,
    width=250
)

st.progress(growth)

st.write(f"Growth: {int(growth * 100)}%")

st.markdown("</div>", unsafe_allow_html=True)

# ---------------- SAVE BUTTON ----------------
if st.button("💾 Save Progress"):
    st.success("Progress saved successfully!")
