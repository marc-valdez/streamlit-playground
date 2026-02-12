import streamlit as sl
import numpy as np
from matplotlib import pyplot as plt

x = np.linspace(0, 10, 100)
bar_x = np.array([1, 2, 3, 4, 5])

opts = sl.sidebar.radio("Select any graph.", options=("Line", "Bar"))
if opts == "Line":
    fig = plt.figure()
    plt.plot(x, np.sin(x))
    plt.plot(x, np.cos(x), '--')
    sl.write(fig)
elif opts == "Bar":
    bar = plt.figure()
    plt.bar(bar_x, bar_x * 10)
    sl.write(bar)
