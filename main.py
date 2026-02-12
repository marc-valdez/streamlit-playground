import streamlit as sl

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
