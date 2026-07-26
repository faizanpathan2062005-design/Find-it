import streamlit as st
import pandas as pd
import os

from database import get_all_items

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
    page_title="View Items",
    page_icon="📋",
    layout="wide"
)

st.title("📋 View All Items")

st.write("Browse all your saved belongings.")

st.divider()

# ==========================================
# LOAD ITEMS
# ==========================================

items = get_all_items()

if len(items) == 0:

    st.info("No items found.")

else:

    data = []

    for item in items:

        data.append({

            "ID": item[0],
            "Item Name": item[1],
            "Category": item[2],
            "Location": item[3],
            "Notes": item[4]

        })

    df = pd.DataFrame(data)

    st.dataframe(

        df,

        use_container_width=True,

        hide_index=True

    )

    st.markdown("---")

    st.subheader("📦 Item Details")

    selected_id = st.selectbox(

        "Select Item ID",

        df["ID"]

    )

    selected = None

    for item in items:

        if item[0] == selected_id:

            selected = item

            break

    if selected:

        st.write(f"**Item Name :** {selected[1]}")
        st.write(f"**Category :** {selected[2]}")
        st.write(f"**Location :** {selected[3]}")
        st.write(f"**Notes :** {selected[4]}")

        if selected[5]:

            if os.path.exists(selected[5]):

                st.image(

                    selected[5],

                    width=300,

                    caption=selected[1]

                )

            else:

                st.warning("Image file not found.")

        else:

            st.info("No image uploaded for this item.")

st.divider()

st.success(

    f"✅ Total Items : {len(items)}"

)