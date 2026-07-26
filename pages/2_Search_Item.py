import streamlit as st
import os

from database import search_item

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
    page_title="Search Item",
    page_icon="🔍",
    layout="wide"
)

st.title("🔍 Search Item")

st.write("Search your stored belongings instantly.")

st.divider()

# ==========================================
# SEARCH
# ==========================================

item_name = st.text_input(
    "Enter Item Name"
)

if st.button(
    "🔍 Search",
    use_container_width=True
):

    if item_name.strip() == "":

        st.warning(
            "Please enter an item name."
        )

    else:

        item = search_item(item_name)

        if item:

            st.success("✅ Item Found")

            st.markdown("### Item Details")

            st.write(f"**Item Name :** {item[1]}")
            st.write(f"**Category :** {item[2]}")
            st.write(f"**Location :** {item[3]}")
            st.write(f"**Notes :** {item[4]}")

            if item[5]:

                if os.path.exists(item[5]):

                    st.image(
                        item[5],
                        width=300,
                        caption=item[1]
                    )

                else:

                    st.warning("Image file not found.")

            else:

                st.info("No image uploaded for this item.")

        else:

            st.error(
                "❌ Item not found."
            )