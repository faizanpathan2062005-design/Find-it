import streamlit as st

from database import (
    get_all_items,
    update_item,
    delete_item
)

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
    page_title="Edit & Delete",
    page_icon="✏️",
    layout="wide"
)

st.title("✏️ Edit & Delete Items")

st.divider()

# ==========================================
# LOAD ITEMS
# ==========================================

items = get_all_items()

if len(items) == 0:

    st.info("No items available.")

    st.stop()

item_names = []

for item in items:

    item_names.append(item[1])

selected_item = st.selectbox(
    "Select Item",
    item_names
)

selected = None

for item in items:

    if item[1] == selected_item:

        selected = item
        break

# ==========================================
# EDIT FORM
# ==========================================

category = st.text_input(
    "Category",
    value=selected[2]
)

location = st.text_input(
    "Location",
    value=selected[3]
)

notes = st.text_area(
    "Notes",
    value=selected[4]
)

col1, col2 = st.columns(2)

with col1:

    if st.button(
        "💾 Update Item",
        use_container_width=True
    ):

        update_item(
            selected[0],
            category,
            location,
            notes
        )

        st.success(
            "Item updated successfully."
        )

with col2:

    if st.button(
        "🗑 Delete Item",
        use_container_width=True
    ):

        delete_item(selected[0])

        st.success(
            "Item deleted successfully."
        )

        st.rerun()
