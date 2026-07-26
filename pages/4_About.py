import streamlit as st

# ==========================================
# LOGIN CHECK
# ==========================================

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:

    st.warning("🔒 Please login first.")

    st.stop()

# ==========================================
# PAGE CONFIG
# ==========================================

st.set_page_config(
    page_title="About",
    page_icon="ℹ️",
    layout="wide"
)

# ==========================================
# ABOUT PAGE
# ==========================================

st.title("ℹ️ About FindIt")

st.markdown("---")

st.markdown("""
# 🔎 FindIt

**FindIt** is an AI-inspired Smart Item Memory Assistant developed to help users
store, organize and quickly locate their personal belongings.

Instead of forgetting where important items are kept, users can save
their item details along with storage location and notes for quick retrieval.
""")

st.markdown("---")

st.subheader("✨ Features")

st.success("""
✅ User Login & Registration

✅ Add New Items

✅ Search Saved Items

✅ View All Items

✅ Edit Existing Items

✅ Delete Items

✅ SQLite Database

✅ Secure Login System

✅ Modern Dashboard
""")

st.markdown("---")

st.subheader("🛠 Technologies Used")

st.info("""
• Python

• Streamlit

• SQLite

• HTML & CSS

• Session State
""")

st.markdown("---")

st.subheader("📦 Database")

st.write("""
The application stores data using SQLite.

Tables used:

• users

• items
""")

st.markdown("---")

st.subheader("🎯 Project Objective")

st.write("""
To help users remember where they have stored important belongings
by providing an easy-to-use item management system.
""")

st.markdown("---")

st.subheader("👨‍💻 Developer")

st.write("""
**Project Name:** FindIt

**Developer:** Faizan Pathan and Team

**Technology:** Python + Streamlit + SQLite
""")

st.markdown("---")

st.success("Thank you for using FindIt ❤️")

st.caption("© 2026 FindIt | Smart Item Memory Assistant")