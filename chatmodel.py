import streamlit as st
user_message = st.chat_input("enter something")
if user_message:
    with st.chat_message("user"):
        st.write(user_message)
    with st.chat_message("assistant"):
        st.write("hello,how can i help you")