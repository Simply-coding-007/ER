import streamlit as st
from openai import OpenAI

st.set_page_config(page_title="EDUMap", layout="wide")
if "page" not in st.session_state:
    st.session_state.page = "login"

def go_to_dashboard():
    st.session_state.page = "dashboard"

def go_to_login():
    st.session_state.page = "login"

def go_to_profile():
    st.session_state.page = "profile"
    

def go_to_chatbot():
    st.session_state.page = "chatbot"

def show_nav():
    st.sidebar.title("Navigation")
    st.sidebar.button("Dashboard",width=400,on_click=go_to_dashboard)
    st.sidebar.button("Profile",width=400,on_click=go_to_profile)
    st.sidebar.button("ChatBot",width=400,on_click=go_to_chatbot)
    st.sidebar.button("Logout",width=400, on_click=go_to_login )
if st.session_state.page == "login":
    st.markdown("""
    <h1 style="font-family: 'Nunito';">
    EDUMap
    </h1>
    """, unsafe_allow_html=True)

    st.subheader("A platform to help students find the right educational resources and opportunities.")    

    email=st.text_input("Enter your email address",key="email") 
    password=st.text_input("Enter your password", type="password",key="password")

    st.button("Login",on_click=go_to_dashboard)


if st.session_state.page == "dashboard":
    st.title("Dashboard")
    st.write("Welcome to the dashboard!")
    
    show_nav()

if st.session_state.page == "profile":
        st.title("Profile")
        show_nav()
        

if st.session_state.page == "chatbot":
        st.title("ChatBot")
        show_nav()
        nvidia_api_key = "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"
        st.session_state.openai_client = OpenAI(
            base_url="https://integrate.api.nvidia.com/v1",
            api_key=nvidia_api_key
        )
        
        if "chat_messages" not in st.session_state:
            st.session_state.chat_messages = [{
                "role": "system",
                "content":('''You are a helpful assistant that provides educational resources and guidance to students.Provide information about educational resources, study tips, and guidance for students seeking academic support.
                give detailed carrer oppourtunities and necessary skills required for the same. Provide information about scholarships,
                  grants, and financial aid options available to students. Provide information about educational institutions, programs, and courses that align with the student's interests and goals. Provide guidance on effective study techniques,
                    time management, and exam preparation strategies. Provide information about online learning platforms, educational apps, and digital resources that can enhance the learning experience. Provide information about internships, apprenticeships,
                      and work-study opportunities for students to gain practical experience in their field of interest. Provide guidance on college applications, admissions processes, and tips for writing compelling personal statements and essays. Provide information about career counseling services, 
                      mentorship programs, and networking opportunities for students to explore potential career paths. Provide information about mental health resources, stress management techniques, and strategies for maintaining a healthy
                  work-life balance while pursuing academic goals.'''
                )
            }]

        for msg in st.session_state.chat_messages:
            if msg["role"] != "system":
                with st.chat_message(msg["role"]):
                    st.markdown(f'<div style="text-align: right; background-color: #DCF8C6; padding: 10px; border-radius: 10px; margin-bottom: 5px;">{msg["content"]}</div>', unsafe_allow_html=True)

        if user_query:=st.chat_input("Ask "):
            st.session_state.chat_messages.append({"role": "user", "content": user_query})
            with st.chat_message("user"):
                st.markdown(f'<div style="text-align: right; background-color: #DCF8C6; padding: 10px; border-radius: 10px; margin-bottom: 5px;">{user_query}</div>', unsafe_allow_html=True)
            
            response = st.session_state.openai_client.chat.completions.create(
                model="openai/gpt-oss-120b",  
                messages=st.session_state.chat_messages,
                max_tokens=500,
                temperature=9,
                top_p=1,
            )
            
            assistant_response = response.choices[0].message.content
            # reasoning = getattr(response.choices[0].message, "reasoning_content", None)

            # if reasoning:
            #     st.write("**Reasoning:**")
            #     st.write(reasoning)

            st.session_state.chat_messages.append({"role": "assistant", "content": assistant_response})
            with st.chat_message("assistant"):
                st.markdown(f'<div style="text-align: left; background-color: #F1F0F0; padding: 10px; border-radius: 10px; margin-bottom: 5px;">{assistant_response}</div>', unsafe_allow_html=True)


