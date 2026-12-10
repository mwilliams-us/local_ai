import streamlit as st

col1, col2, col3 = st.columns(3)

with col1:
    st.write("Column 1")
    st.metric("Temperature", "72F", "1.2F")

with col2:
    st.write("Column 2")
    st.metric("Wind", "9 mph", "-8%")

with col3:
    st.write("Column 3")
    st.metric("Humidity", "86%", "4%")