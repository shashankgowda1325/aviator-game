import streamlit as st
import plotly.graph_objects as go
import time

from rng import generate_server_seed, generate_crash_point
from game import game_animation

st.set_page_config(
    page_title="Aviator Clone",
    layout="wide"
)

st.title("✈️ AVIATOR CRASH GAME")

if "balance" not in st.session_state:
    st.session_state.balance = 1000

col1, col2 = st.columns([1,2])

with col1:

    st.subheader("BET PANEL")

    bet_amount = st.number_input(
        "Bet Amount",
        min_value=1,
        max_value=1000,
        value=10
    )

    auto_cashout = st.number_input(
        "Auto Cashout",
        min_value=1.01,
        max_value=100.0,
        value=2.0
    )

    st.write(f"Balance: ₹{st.session_state.balance}")

    start = st.button("START ROUND")

with col2:

    chart_placeholder = st.empty()

if start:

    if bet_amount > st.session_state.balance:
        st.error("Insufficient balance")
        st.stop()

    st.session_state.balance -= bet_amount

    server_seed = generate_server_seed()

    crash_point, hashed_seed = generate_crash_point(server_seed)

    st.write("### Provably Fair Hash")
    st.code(hashed_seed)

    history = []

    multiplier = 1.00

    crashed = False

    while multiplier < crash_point:

        history.append(multiplier)

        fig = go.Figure()

        fig.add_trace(
            go.Scatter(
                y=history,
                mode='lines',
                line=dict(color='green', width=4)
            )
        )

        fig.update_layout(
            template="plotly_dark",
            height=500,
            xaxis_title="Time",
            yaxis_title="Multiplier",
            yaxis_range=[1, max(crash_point + 1, 5)]
        )

        chart_placeholder.plotly_chart(
            fig,
            use_container_width=True
        )

        if multiplier >= auto_cashout and not crashed:

            winnings = bet_amount * auto_cashout

            st.success(
                f"Auto cashed out at {auto_cashout}x"
            )

            st.session_state.balance += winnings

            crashed = True

        multiplier += 0.03

        time.sleep(0.05)

    st.error(f"CRASHED at {crash_point}x")

    st.write("### Server Seed")
    st.code(server_seed)