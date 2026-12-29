import random
import streamlit as st

st.set_page_config(page_title="Kaun Banega Crorepati", page_icon="🏆")
st.title("🏆 Kaun Banega Crorepati 🏆")

ques = [
    ["Capital of Rajasthan?", "jaipur", 10],
    ["3rd planet in solar system", "earth", 14],
    ["M.S Dhoni daughter's name?", "ziva", 7],
    ["jai ho!", "ghannu baba ki", 75],
    ["honey ke papa ka naam", "suresh", 51],
    ["pooji ke pita shree ka name", "hanuman", 99]
]

# Initialize game state
if "avai_idx" not in st.session_state:
    idx = list(range(len(ques)))
    random.shuffle(idx)
    st.session_state.avai_idx = idx
    st.session_state.curr_idx = st.session_state.avai_idx.pop()
    st.session_state.q_num = 1
    st.session_state.won = 0
    st.session_state.answered = False
    st.session_state.feedback = ""

def restart_game():
    idx = list(range(len(ques)))
    random.shuffle(idx)
    st.session_state.avai_idx = idx
    st.session_state.curr_idx = st.session_state.avai_idx.pop()
    st.session_state.q_num = 1
    st.session_state.won = 0
    st.session_state.answered = False
    st.session_state.feedback = ""

# Show current winnings
st.caption(f"Current Winnings: ₹{st.session_state.won} Crore")

# Active Question Screen
if st.session_state.q_num <= len(ques):
    curr = ques[st.session_state.curr_idx]
    st.subheader(f"Aapke samne hai sawal no. {st.session_state.q_num}")
    st.write(f"### {curr[0]}")

    user_ans = st.text_input(
        "Aap ka jawab hai:",
        key=f"input_{st.session_state.q_num}",
        disabled=st.session_state.answered
    )

    if not st.session_state.answered:
        if st.button("Lock Kar Diya Jaye 🔒", type="primary"):
            if user_ans.strip().lower() == curr[1].lower():
                st.session_state.won += curr[2]
                st.session_state.feedback = f"✅ Aap jit te hai {curr[2]} Crore!"
            else:
                st.session_state.feedback = "❌ Sorry aap jit te hai 👍"
            st.session_state.answered = True
            st.rerun()
    else:
        st.info(st.session_state.feedback)
        if st.session_state.q_num < len(ques):
            st.write("Kya aap tayar hai agle sawal ke liye?")
            if st.button("Agla Sawal ➡️"):
                st.session_state.q_num += 1
                st.session_state.curr_idx = st.session_state.avai_idx.pop()
                st.session_state.answered = False
                st.session_state.feedback = ""
                st.rerun()
        else:
            if st.button("Final Score Dekhein 🎉"):
                st.session_state.q_num += 1
                st.rerun()

# Game Over Screen
else:
    st.success(f"🎉 aap jit te hai pure {st.session_state.won} Crore!")
    if st.button("Play Again 🔄"):
        restart_game()
        st.rerun()
