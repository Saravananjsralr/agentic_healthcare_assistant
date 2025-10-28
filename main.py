from app.agents import HealthcareAgent
from app.rag import RagRetriever
from app.memory import PatientMemory
from app.api_tools import AppointmentAPI, RecordsManager
from app.streamlit_ui import run_streamlit
from app.logger import setup_logger

def main():
    logger = setup_logger()
    memory = PatientMemory(data_dir="data/")
    retriever = RagRetriever(memory_db_dir="data/")
    agent = HealthcareAgent(memory, retriever, logger)
    appt_api = AppointmentAPI(schedule_source="data/records.xlsx")
    records_manager = RecordsManager(pdf_dir="data/")
    run_streamlit(agent, appt_api, records_manager)

if __name__ == "__main__":
    main()
