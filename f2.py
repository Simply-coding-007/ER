import streamlit as st

PAGE_LOGIN = "login"
PAGE_DASHBOARD = "dashboard"
PAGE_PROFILE = "profile"
PAGE_CHATBOT = "chatbot"

st.set_page_config(page_title="EDUMap", layout="wide")
st.session_state.setdefault("page", PAGE_LOGIN)

def set_page(page: str):
    st.session_state.page = page

def render_nav():
    st.sidebar.title("Navigation")
    st.sidebar.button("Dashboard", on_click=set_page, args=(PAGE_DASHBOARD,), key="nav_dashboard")
    st.sidebar.button("Profile", on_click=set_page, args=(PAGE_PROFILE,), key="nav_profile")
    st.sidebar.button("ChatBot", on_click=set_page, args=(PAGE_CHATBOT,), key="nav_chatbot")
    st.sidebar.button("Logout", on_click=set_page, args=(PAGE_LOGIN,), key="nav_logout")

def render_login():
    st.markdown("<h1>EDUMap</h1>", unsafe_allow_html=True)
    st.subheader("A platform to help students find the right educational resources and opportunities.")
    with st.form("login_form"):
        st.text_input("Email", key="email")
        st.text_input("Password", type="password", key="password")
        if st.form_submit_button("Login"):
            set_page(PAGE_DASHBOARD)

def render_dashboard():
    st.title("Dashboard")
    st.write("Welcome to the dashboard!")
    render_nav()

def render_profile():
    st.title("Profile")
    render_nav()

def render_chatbot():
    st.title("ChatBot")
    render_nav()

PAGE_ROUTER = {
    PAGE_LOGIN: render_login,
    PAGE_DASHBOARD: render_dashboard,
    PAGE_PROFILE: render_profile,
    PAGE_CHATBOT: render_chatbot,
}

PAGE_ROUTER[st.session_state.page]()