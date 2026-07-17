import streamlit as st
from openai import OpenAI


if "openai_client" not in st.session_state:
            st.session_state.openai_client = OpenAI(api_key=OPENAI_API_KEY)
        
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

        if msg in st.session_state.chat_messages:
            if msg["role"] != "system":
                with st.chat_message(msg["role"]):
                st.markdown(f'<div style="text-align: right; background-color: #DCF8C6; padding: 10px; border-radius: 10px; margin-bottom: 5px;">{msg["content"]}</div>', unsafe_allow_html=True)

        if user_query:=st.chat_input("Ask "):
            st.session_state.chat_messages.append({"role": "user", "content": user_query})
            with st.chat_message("user"):
                st.markdown(f'<div style="text-align: right; background-color: #DCF8C6; padding: 10px; border-radius: 10px; margin-bottom: 5px;">{user_query}</div>', unsafe_allow_html=True)
            
            response = st.session_state.openai_client.chat.completions.create(
                model="gpt-4o-mini",
                messages=st.session_state.chat_messages,
                max_tokens=500,
            )
            
            assistant_response = response.choices[0].message["content"]
            st.session_state.chat_messages.append({"role": "assistant", "content": assistant_response})
            with st.chat_message("assistant"):
                st.markdown(f'<div style="text-align: left; background-color: #F1F0F0; padding: 10px; border-radius: 10px; margin-bottom: 5px;">{assistant_response}</div>', unsafe_allow_html=True)    