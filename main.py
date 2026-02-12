import streamlit as sl
import pandas as pd
import time as t
from datetime import time

sl.markdown("""
<style>
.stMainMenu.st-emotion-cache-czk5ss.e1vxtby88
{
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)

sl.title("Streamlit Playground")
sl.subheader("Learning Streamlit")

sl.header("Header")
sl.text("I am some paragraph.")

sl.markdown("---")
sl.markdown("**Bold Markdown Text**")


sl.latex(r"\begin{pmatrix}a&b\\c&d\end{pmatrix}")
sl.caption("I am a caption.")

json={"a": 123, "b": 456}
sl.json(json)


code = """
print("hello, world")
def func():
    return 0
"""
sl.code(code)

sl.write("---")
sl.write("## This is a Swiss Army Knife")

sl.metric(label="Positive Wind Speed", value="120ms⁻¹", delta="1.2ms⁻¹")
sl.metric(label="Negative Wind Speed", value="120ms⁻¹", delta="-1.2ms⁻¹")

table=pd.DataFrame({"Column 1": [1, 2, 3, 4, 5, 6], "Column 2": [11, 12, 13, 14, 15, 16]})
sl.table(table)
sl.dataframe(table)

sl.write("---")
sl.write("# Media")
sl.image("./media/astolfo.webp", caption="Astolfo", width=128)
sl.audio("./media/rizz-sound-effect.mp3")
sl.video("./media/foxy.mp4")

sl.write("---")
sl.write("# Checkbox")
def onCheckboxChange():
    print(sl.session_state.gay)

gay_state = sl.checkbox(label="I am not gay.", value=0, key="gay", on_change=onCheckboxChange)
if gay_state:
    sl.write("You are gay.")
else:
    sl.write("You are in denial.")

sl.write("# Radiobutton")
admission = sl.radio("Do you like men?", options=("Yes", "No"))
if admission == "Yes":
    sl.write("I told you so.")
else:
    sl.write("Keep coping.")

sl.write("# Button")
def onButtonClicked():
    print("Button Clicked!")
button = sl.button("Click Me!", on_click=onButtonClicked)

sl.write("# Select Box")
select = sl.selectbox(label="Dropdown Menu", options=("Option 1", "Option 2", "Option 3"))
sl.write(f"You chose {select}")

sl.write("# Multiselect Box")
multiselect = sl.multiselect(label="Multiselect Menu", options=("Option 1", "Option 2", "Option 3"))
sl.write(f"You chose {multiselect}")

sl.write("---")
sl.write("# Slider")
def onSliderChange():
    print(slider_value)
slider_value = sl.slider(label="This is a slider.", value=69, min_value=-420, max_value=420, on_change=onSliderChange)

sl.write("# Select Slider")
sl.select_slider(label="This is a select slider.", options=["Straight", "Asexual", "Gay"])

sl.write("# Form Input")
name = sl.text_input("Please enter your name.")

bio = sl.text_area("Write a little about yourself", max_chars=300)

sl.write("# Datetime Input")
alarm = sl.datetime_input("Set a reminder.")

sl.write("# Date Input")
date = sl.date_input("When were you born?")

def converter(value: str):
    m, s, mm = value.split(":")
    tot = int(m)*60+int(s)
    return tot

sl.write("# Time Input")
val = sl.time_input("How many seconds do you last?", value=time(minute=0, second=0), step=60)
if str(val) == "00:00:00":
    sl.write("Please be honest.")
else:
    print(val)
    sec = converter(str(val))
    sl.write(f"You will die in {sec} seconds.")

    bar = sl.progress(0)
    per = sec/100
    status = sl.empty()
    for i in range(100):
        bar.progress(i+1)
        status.write(f"{str(i+1)}%")
        t.sleep(per)

