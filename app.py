import streamlit as st

st.title("Smart Agriculture Management System")

land = st.number_input("Enter land area (acres):", min_value=1.0)

crop = st.selectbox("Select Crop:", ["Wheat", "Rice", "Corn"])

if crop == "Wheat":
    seed_per_acre = 50
    spray_per_acre = 2
elif crop == "Rice":
    seed_per_acre = 35
    spray_per_acre = 3
else:
    seed_per_acre = 25
    spray_per_acre = 2.5

total_seed = land * seed_per_acre
total_spray = land * spray_per_acre

st.write("### Results:")
st.write(f"Seed Required: {total_seed} kg")
st.write(f"Spray Required: {total_spray} liters")
