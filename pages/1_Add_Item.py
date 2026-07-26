import streamlit as st
import os

from database import save_item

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
    page_title="Add Item",
    page_icon="➕",
    layout="wide"
)

st.title("➕ Add New Item")

st.write("Store your important belongings with their location.")

st.divider()

# ==========================================
# INPUTS
# ==========================================

item_name = st.text_input(
    "Item Name"
)

category = st.selectbox(

    "Category",

    [
        "Documents",
        "Electronics",
        "Jewellery",
        "Clothes",
        "Keys",
        "Others"
    ]

)

location = st.text_input(
    "Storage Location"
)

notes = st.text_area(
    "Notes"
)

image = st.file_uploader(

    "Upload Image",

    type=[
        "png",
        "jpg",
        "jpeg"
    ]

)

# ==========================================
# SAVE
# ==========================================

if st.button(
    "💾 Save Item",
    use_container_width=True
):

    image_path = ""

    if image is not None:

        os.makedirs("images", exist_ok=True)

        image_path = os.path.join(
            "images",
            image.name
        )

        with open(image_path, "wb") as f:

            f.write(image.getbuffer())

    save_item(

        item_name,

        category,

        location,

        notes,

        image_path

    )

    st.success("✅ Item saved successfully!")

    st.balloons()