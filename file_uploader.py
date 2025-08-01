import streamlit as st
uploaded_file = st.file_uploader(label = "upload a file here",accept_multiple_files=True)
if (uploaded_file):
    for files in uploaded_file:
        byte_data = files.read()
        st.write("filename:",files.name)
        st.write(byte_data)
        # st.write(uploaded_file)
        with open(f"uploads\{files.name}","wb") as f:
            f.write(byte_data)
