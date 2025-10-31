import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# ---------------------------
# Streamlit UI
# ---------------------------
st.set_page_config(page_title="Option Algo Manipulation Simulator", layout="centered")
st.title("💹 Option Algo Manipulation Simulator")

st.write("""
This simulation demonstrates how an **algo trader** in an **illiquid option market**
can manipulate prices by adjusting bids and asks around a *fair value*,
causing human traders to overpay.
""")

# ---------------------------
# Input Parameters
# ---------------------------
col1, col2, col3 = st.columns(3)
with col1:
    fair_price = st.number_input("Fair Value of Option", 10.0, 200.0, 40.0, 1.0)
with col2:
    algo_bid = st.number_input("Initial Algo Bid", 0.0, 100.0, 20.0, 1.0)
with col3:
    algo_ask = st.number_input("Initial Algo Ask", 0.0, 200.0, 80.0, 1.0)

human_start = st.number_input("Human Start Bid", 0.0, 100.0, 21.0, 1.0)
step = st.number_input("Human Increment Step", 1.0, 20.0, 5.0, 1.0)
sell_trigger_pct = st.slider("Sell Trigger (% above fair value)", 0, 100, 20)
sell_trigger = fair_price * (1 + sell_trigger_pct / 100)

run = st.button("▶️ Run Simulation")

# ---------------------------
# Simulation Logic
# ---------------------------
if run:
    human_bid = human_start
    records = []

    while True:
        if human_bid < fair_price:
            algo_bid = human_bid + 1
            action = f"Algo raises bid to {algo_bid:.2f}"
        elif human_bid <= sell_trigger:
            action = f"Human bids {human_bid:.2f} (above fair) → Algo sells!"
            records.append({
                "Human Bid": human_bid,
                "Algo Bid": algo_bid,
                "Algo Ask": human_bid,
                "Action": action
            })
            break
        else:
            break

        records.append({
            "Human Bid": human_bid,
            "Algo Bid": algo_bid,
            "Algo Ask": algo_ask,
            "Action": action
        })

        human_bid += step

    # ---------------------------
    # Results DataFrame
    # ---------------------------
    df = pd.DataFrame(records)
    st.subheader("📋 Simulation Steps")
    st.dataframe(df, use_container_width=True)

    # ---------------------------
    # Plot Evolution
    # ---------------------------
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.plot(df["Human Bid"], label="Human Bid", marker="o")
    ax.plot(df["Algo Bid"], label="Algo Bid", marker="s")
    ax.axhline(fair_price, color="green", linestyle="--", label="Fair Value")
    ax.axhline(sell_trigger, color="red", linestyle="--", label=f"Sell Trigger ({sell_trigger_pct}%)")
    ax.set_xlabel("Step")
    ax.set_ylabel("Price")
    ax.set_title("Algo vs Human Bidding Dynamics")
    ax.legend()
    st.pyplot(fig)

    # ---------------------------
    # Trade Summary
    # ---------------------------
    last_trade = df.iloc[-1]
    human_paid = last_trade["Human Bid"]
    loss = human_paid - fair_price

    st.subheader("💰 Trade Summary")
    st.write(f"""
    **Trade executed at:** {human_paid:.2f}  
    **Fair Value:** {fair_price:.2f}  
    **Loss to Human Trader:** {loss:.2f}  
    **Algo resets** to Bid = 20, Ask = 80
    """)

    st.success("Simulation Complete ✅")

else:
    st.info("Press **Run Simulation** to see how the algo behaves.")

