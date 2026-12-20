import streamlit as st


def header_home():
    URL="https://i.ibb.co/YTYGn5qV/logo.png"

    st.markdown(f"""
    <div style='display:flex; flex-direction:column; align-items:center; justify-content:center; margin-bottom:30px'>
        <img src='{URL}'style='height:100px';/>
        <h1 style='text-align:center; color:#e0e3ff'>SNAP<br>CLASS</h1>
    </div>
    
    """,unsafe_allow_html=True)