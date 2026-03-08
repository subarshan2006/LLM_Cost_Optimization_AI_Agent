import streamlit as st
from agent import process_query

st.title("LLM Cost Optimization Agent")

query = st.text_area("Enter your query")

if st.button("Run Optimization Agent"):
    result = process_query(query)
    
    st.write("Response:", result["response"])
    st.write("Model Used:", result["model"])
    st.write("Complexity:", result["complexity"])
    st.write("Estimated Cost:", result["cost"])