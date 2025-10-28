import streamlit as st

def run_streamlit(agent, appt_api, records_manager):
    st.title("Agentic Healthcare Assistant")
    user_query = st.text_input("Enter your medical request:")
    if user_query:
        response = agent.process_query(user_query)
        st.write("Agent Response:", response)
    st.header("Patient Records")
    st.dataframe(records_manager.load_records())
