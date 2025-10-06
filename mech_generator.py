import streamlit as st
import random

st.set_page_config(page_title="Mechtober Mech Verb Generator", page_icon="🤖", layout="centered")

st.title("🤖 Mechtober Mech Verb Generator")
st.markdown("Generate random mech concepts for your **#Mechtober** challenge!")

# --- Verb Categories ---
movement = [
    "walks", "runs", "jumps", "hovers", "flies", "climbs", "glides", "rolls", "leaps", "floats",
    "crawls", "sprints", "burrows", "vaults", "dashes"
]

combat = [
    "shoots", "blasts", "strikes", "slashes", "crushes", "fires", "bombs", "pierces",
    "launches", "destroys", "charges", "pummels", "shreds", "flamethrows", "electrocutes"
]

utility = [
    "drills", "mines", "harvests", "repairs", "constructs", "scans", "carries", "lifts",
    "tows", "extracts", "assembles", "pushes", "pulls", "collects"
]

support = [
    "shields", "heals", "protects", "assists", "scouts", "tracks", "communicates", "warns",
    "defends", "anchors", "guides"
]

special = [
    "teleports", "cloaks", "hacks", "jams", "absorbs", "recharges", "projects", "morphs",
    "replicates", "warps", "disrupts", "synthesizes"
]

categories = {
    "Movement": movement,
    "Combat": combat,
    "Utility": utility,
    "Support": support,
    "Special": special
}

# --- App UI ---
st.subheader("Choose categories to combine")
selected = st.multiselect(
    "Pick one or more categories:",
    options=list(categories.keys()),
    default=["Movement", "Combat"]
)

if st.button("Generate Mech! 🚀"):
    if selected:
        chosen_verbs = [random.choice(categories[c]) for c in selected]
        mech_name = " ".join(word.capitalize() for word in chosen_verbs)
        mech_style = random.choice(["Unit", "Walker", "Drone", "Titan", "Gear", "Frame", "Construct"])
        st.markdown(f"### ⚙️ **{mech_name} {mech_style}**")
    else:
        st.warning("Select at least one category to generate a mech!")

st.caption("Made for Mechtober — build, draw, or imagine your mech of the day!")

