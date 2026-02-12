import streamlit as sl
import pandas as pd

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
