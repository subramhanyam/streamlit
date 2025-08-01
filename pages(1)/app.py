#refference - https://www.geeksforgeeks.org/python/a-beginners-guide-to-streamlit/
import streamlit as st
#1.title
st.title("hello")
#2.header
st.header("header")
st.subheader("SUBHEADER".lower())
#3.text
st.text("this is a text")
#4.markdown
st.markdown("### this is a markdown")
#5.success,info,warning,error,exception
st.success("success")
st.info('info')
st.warning("warning")
st.error("error")
st.exception(ZeroDivisionError("you are dividing with zero"))
#6.write
st.write("hello")
st.write(range(1,10))
#7.image
import cv2
img = cv2.imread("test.jpeg")
img = cv2.cvtColor(img,cv2.COLOR_RGB2BGR)
st.image(img)
# 8.Display a checkbox with the label 'Show/Hide'
if st.checkbox("Show/Hide"):
    # Show this text only when the checkbox is checked
    st.text("Showing the widget")
#9.RADIO button
# Create a radio button to select gender
status = st.radio("Select Gender:", ['Male', 'Female'])

# Display the selected option using success message
if status == 'Male':
    st.success("Male",icon="✅")
else:
    st.success("Female",icon="✅")
#10.selectiob-box
# Create a dropdown menu for selecting a hobby
hobby = st.selectbox("Select a Hobby:", ['Dancing', 'Reading', 'Sports'])

# Display the selected hobby
st.write("Your hobby is:", hobby)
#11.multiselect box
hobby = st.multiselect("Select a Hobby:", ['Dancing', 'Reading', 'Sports'])
st.write(f"you have {len(hobby)} hobbies")
#11.button
# A simple button that does nothing
st.button("Click Me")

# A button that displays text when clicked
if st.button("About"):
    st.text("Welcome to GeeksForGeeks!")
#12.text box
txt = st.text_input("please enter some thing")
st.write(txt)
#13.multi page
#html file name
st.set_page_config(page_title="test streamlit")
#create a folder named pages contaning al the multipages
st.sidebar.success("select any page")
#or
with st.sidebar:
    st.success("selact ant page")