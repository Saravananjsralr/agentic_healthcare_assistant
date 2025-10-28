import openpyxl

class PatientMemory:
    def __init__(self, data_dir):
        self.records_path = f"{data_dir}/records.xlsx"
        self.records = self._load_records()

    def _load_records(self):
        wb = openpyxl.load_workbook(self.records_path)
        sheet = wb.active
        records = []
        for row in sheet.iter_rows(min_row=2, values_only=True):
            rec = {
                "Phone": row[0],
                "Email": row[1],
                "Name": row[2],
                "Age": row[3],
                "Gender": row[4],
                "Address": row[5],
                "Summary": row[6]
            }
            records.append(rec)
        return records

    def lookup(self, query):
        for record in self.records:
            if record["Name"] and record["Name"].lower() in query.lower():
                return record
        return {"Name": "Unknown", "condition": "Unknown"}
