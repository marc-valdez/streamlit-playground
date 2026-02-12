import streamlit as sl

sl.title("User Registration Form", text_alignment="center")

with sl.form(key="form2", clear_on_submit=True):
    col1, col2 = sl.columns(2)
    f_name = col1.text_input("First Name")
    l_name = col2.text_input("Last Name")
    sl.text_input("Email Address")
    sl.text_input("Password", type="password")
    sl.text_input("Confirm Password", type="password")
    month, day, year = sl.columns(3)
    month.selectbox("Month", options=["January", "February", "March"])
    day.selectbox("Day", options=(range(1, 32)))
    year.selectbox("Year", options=(range(2000, 2078)))
    s_state = sl.form_submit_button()

    if s_state:
        if f_name == "" and l_name == "":
            sl.warning("Please fill the above fields")
        else:
            print(f_name, l_name)
            sl.success("Submitted successfully")


form=sl.form(key="form1")
form.text_area("Tell us a little about yourself.")
form.form_submit_button()
