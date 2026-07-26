import streamlit as st
import random

from database import (
    create_users_table,
    register_user,
    login_user,
    get_total_items
)


# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="FindIt",
    page_icon="🔎",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =====================================================
# CREATE DATABASE TABLE
# =====================================================

create_users_table()


# =====================================================
# SESSION STATE
# =====================================================

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "username" not in st.session_state:
    st.session_state.username = ""


# =====================================================
# BACKGROUND
# =====================================================

if st.session_state.logged_in:

    page_background = "#FFFFFF"

else:

    page_background = (
        "linear-gradient(-45deg,"
        "#0F172A,#1E3A8A,#2563EB,#0EA5E9)"
    )


# =====================================================
# CUSTOM CSS
# =====================================================

st.markdown(f"""

<style>


@import url(
'https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap'
);


html, body, [class*="css"] {{

    font-family:'Poppins',sans-serif;

}}



#MainMenu {{

    visibility:hidden;

}}


header {{

    visibility:hidden;

}}


footer {{

    visibility:hidden;

}}



.stApp {{

    background:{page_background};

    background-size:400% 400%;

}}



.stTextInput input {{

    background:white !important;

    color:black !important;

    border-radius:12px !important;

    height:46px;

}}



.stButton>button {{

    width:100%;

    height:48px;

    border:none;

    border-radius:12px;

    background:
    linear-gradient(
    90deg,
    #2563EB,
    #3B82F6
    );

    color:white;

    font-size:17px;

    font-weight:600;

}}



.stButton>button:hover {{

    background:
    linear-gradient(
    90deg,
    #1D4ED8,
    #2563EB
    );

}}



.glass {{

    width:460px;

    margin:auto;

    margin-top:50px;

    padding:35px;

    border-radius:25px;

    background:
    rgba(255,255,255,.15);

    backdrop-filter:blur(20px);

    border:
    1px solid rgba(255,255,255,.2);

    box-shadow:
    0 8px 32px rgba(0,0,0,.35);

}}



.logo {{

    text-align:center;

    font-size:70px;

}}



.title {{

    text-align:center;

    color:white;

    font-size:42px;

    font-weight:700;

}}



.subtitle {{

    text-align:center;

    color:#DBEAFE;

    font-size:16px;

    margin-bottom:25px;

}}



.stTabs [data-baseweb="tab-list"] {{

    justify-content:center;

}}



.stTabs [data-baseweb="tab"] {{

    color:white;

    font-weight:600;

}}



label {{

    color:white !important;

}}


section[data-testid="stSidebar"] {{

    background:white;

}}


</style>

""", unsafe_allow_html=True)



# =====================================================
# LOGIN / REGISTER
# =====================================================

if not st.session_state.logged_in:

    login_tab, register_tab = st.tabs(
        ["🔐 Login", "📝 Register"]
    )


    # ================= LOGIN =================

    with login_tab:

        st.markdown(
            "<h1 style='text-align:center;'>🔎 FindIt</h1>",
            unsafe_allow_html=True
        )

        st.markdown(
            "<p style='text-align:center;'>Welcome Back! Sign in to continue.</p>",
            unsafe_allow_html=True
        )


        username = st.text_input(
            "Username",
            key="login_username"
        )


        password = st.text_input(
            "Password",
            type="password",
            key="login_password"
        )


        if st.button(
            "Login",
            use_container_width=True
        ):

            user = login_user(
                username.strip(),
                password
            )


            if user:

                st.session_state.logged_in = True
                st.session_state.username = username.strip()

                st.success(
                    "Login Successful!"
                )

                st.rerun()

            else:

                st.error(
                    "Invalid Username or Password"
                )



    # ================= REGISTER =================

    with register_tab:

        st.markdown(
            "<h1 style='text-align:center;'>📝 Create Account</h1>",
            unsafe_allow_html=True
        )

        st.markdown(
            "<p style='text-align:center;'>Register for FindIt</p>",
            unsafe_allow_html=True
        )


        new_username = st.text_input(
            "Create Username",
            key="register_username"
        )


        new_password = st.text_input(
            "Create Password",
            type="password",
            key="register_password"
        )


        confirm_password = st.text_input(
            "Confirm Password",
            type="password",
            key="confirm_password"
        )


        if st.button(
            "Create Account",
            use_container_width=True
        ):


            if new_username.strip() == "" or new_password.strip() == "":

                st.warning(
                    "Please fill all fields."
                )


            elif new_password != confirm_password:

                st.error(
                    "Passwords do not match."
                )


            else:

                success = register_user(
                    new_username.strip(),
                    new_password
                )


                if success:

                    st.success(
                        "Registration Successful!"
                    )

                    st.info(
                        "Please login with your new account."
                    )


                else:

                    st.error(
                        "Username already exists."
                    )


    st.markdown(
        """
        <div style="text-align:center;color:white;margin-top:20px;">
        © 2026 FindIt | Smart Item Memory Assistant
        </div>
        """,
        unsafe_allow_html=True
    )


    st.stop()

    # =====================================================
# SIDEBAR
# =====================================================

with st.sidebar:

    st.image(
        "https://img.icons8.com/fluency/96/search.png",
        width=70
    )

    st.title("FindIt")

    st.success(
        f"Welcome {st.session_state.username}"
    )

    st.markdown("---")

    st.write(
        "📦 Smart Item Memory Assistant"
    )


    st.info(
        """
Use the Pages menu below to navigate.

➕ Add Item

🔍 Search Item

📋 View All Items

✏️ Edit & Delete

ℹ️ About
"""
    )


    st.markdown("---")


    if st.button(
        "🚪 Logout",
        use_container_width=True
    ):

        st.session_state.logged_in = False
        st.session_state.username = ""

        st.rerun()



# =====================================================
# HOME PAGE
# =====================================================


st.title("🔎 FindIt")


st.subheader(
    "AI Smart Item Memory Assistant"
)


st.success(
    f"Welcome, {st.session_state.username}! 👋"
)


st.write(
"""
FindIt helps you remember where your important
belongings are stored.

You can save items with:

• Name

• Category

• Storage Location

• Notes

• Image

and quickly search them whenever needed.
"""
)


st.divider()

# =====================================================
# WHY CHOOSE FINDIT
# =====================================================

st.header("✨ Why Choose FindIt?")


left, right = st.columns(2)


with left:

    st.success(
        "📦 Smart Storage"
    )

    st.write(
        """
Save item name,
category,
location,
notes and image
in one place.
"""
    )


with right:

    st.success(
        "⚡ Instant Search"
    )

    st.write(
        """
Quickly search your belongings
and know exactly where
they are stored.
"""
    )


st.divider()



# =====================================================
# GET STARTED
# =====================================================

st.header("🚀 Get Started")


st.info(
"""
Use the pages available in the sidebar:

🏠 Home

➕ Add Item

🔍 Search Item

📋 View All Items

✏️ Edit & Delete

ℹ️ About
"""
)


st.divider()



# =====================================================
# FEATURES
# =====================================================

st.header("⭐ Features")


feature1, feature2, feature3 = st.columns(3)


with feature1:

    st.success(
        "🔒 Secure Login"
    )

    st.write(
        """
Create your own account and
securely manage your stored items.
"""
    )



with feature2:

    st.success(
        "🗂 Easy Management"
    )

    st.write(
        """
Add, edit, delete and
search your belongings
within seconds.
"""
    )



with feature3:

    st.success(
        "⚡ Fast Access"
    )

    st.write(
        """
Quickly locate your important
items whenever you need them.
"""
    )


st.divider()



# =====================================================
# PROJECT INFORMATION
# =====================================================

st.header("ℹ️ About FindIt")


st.write(
"""
**FindIt** is a Smart Item Memory Assistant
developed using **Python, Streamlit and SQLite**.

It helps users store and remember the
location of important belongings.

Main Features:

• User Login & Registration

• Add New Item

• Search Item

• View All Items

• Edit & Delete Items

• SQLite Database Storage
"""
)


st.divider()



# =====================================================
# STATISTICS
# =====================================================

st.header("📈 Statistics")


total_items = get_total_items()


col1, col2 = st.columns(2)


with col1:

    st.metric(
        "📦 Stored Items",
        total_items
    )



with col2:

    st.metric(
        "👤 Logged In User",
        st.session_state.username
    )


st.divider()



# =====================================================
# THANK YOU
# =====================================================

st.success(
    "Thank you for using FindIt!"
)


st.write(
"""
We hope FindIt helps you organise and
remember your belongings easily.
"""
)


st.divider()



# =====================================================
# FOOTER
# =====================================================

st.markdown(
"""
<hr>

<div style="
text-align:center;
color:gray;
font-size:15px;
">

<b>© 2026 FindIt</b>
<br>

Smart Item Memory Assistant

<br><br>

Developed using ❤️ Python • Streamlit • SQLite

</div>

""",
unsafe_allow_html=True
)