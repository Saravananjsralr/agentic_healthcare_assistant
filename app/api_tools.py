import openpyxl
import os

class AppointmentAPI:
    def __init__(self, schedule_source):
        self.schedule_source = schedule_source
        self.slots = self.load_slots()

    def load_slots(self):
        wb = openpyxl.load_workbook(self.schedule_source)
        schedule = []
        sheet = wb.active
        for row in sheet.iter_rows(min_row=2, values_only=True):
            schedule.append({
                "Name": row[2],
                "Date": "2025-10-31",
                "Time": "10:00",
                "Status": "Available"
            })
        return schedule

    def book_slot(self, patient_name, preferred_time):
        for slot in self.slots:
            if slot["Status"] == "Available":
                slot["Status"] = "Booked"
                slot["BookedBy"] = patient_name
                slot["Date"] = preferred_time
                return slot
        return {"Status": "No slots available"}

class RecordsManager:
    def __init__(self, pdf_dir):
        self.pdf_dir = pdf_dir

    def load_records(self):
        return [{"file": fname} for fname in os.listdir(self.pdf_dir) if fname.endswith(".pdf")]
