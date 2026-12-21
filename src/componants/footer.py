import streamlit as st


def footer_home():
    URL="https://i.ibb.co/YTYGn5qV/Tinku_kashyap "

    st.markdown(f"""
    <div style='display:flex; align-items:center; gap:6px; justify-content:center; margin-top:2rem'>
        <p style="font-weight:bold; color:whight;">Created with ❤️</p>
        <img src='{URL}'style="max-height:25px" >
        <p></p>
    </div>
    
    """,unsafe_allow_html=True)