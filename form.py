import streamlit as sl

sl.title("User Registration Form")

with sl.form(key="form2"):
    col1, col2 = sl.columns(2)
    col1.text_input("First Name")
    col2.text_input("Last Name")
    sl.text_input("Email Address")
    sl.text_input("Password", type="password")
    sl.text_input("Confirm Password", type="password")
    sl.form_submit_button()

form=sl.form(key="form1")
form.text_area("Tell us a little about yourself.")
form.form_submit_button()
