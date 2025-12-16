# Streamlit06.py
import streamlit as st

st.header("這是一個章節展示元素 ")
st.subheader("這是一個子章節展示元素 ")
st.text("這是普通文字展示元素")

python_code = """def hello():
    print ("你好 ,Streamlit ! ")
"""

# 預設說明文件
st.caption("程式區塊 1: Python 程式")
st.caption("<i> 程式區塊1: Python 程式 </i>", unsafe_allow_html=True)

# 叠中對齊的說明文字樣式
st.caption("<center> 程式區塊 1: Python 程式 </center>", unsafe_allow_html=True)
st.code(python_code)

