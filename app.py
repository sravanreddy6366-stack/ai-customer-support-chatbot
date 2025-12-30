import streamlit as st

st.title("Customer Support Chatbot")

user_input = st.text_input("You:")

if user_input:
    if "order" in user_input.lower():
        st.write("Bot: Please provide your order ID.")
    elif "refund" in user_input.lower():
        st.write("Bot: I can help you with refunds.")
    else:
        st.write("Bot: Let me assist you with that.")
