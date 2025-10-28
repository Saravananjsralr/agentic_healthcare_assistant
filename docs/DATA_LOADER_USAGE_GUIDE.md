# Data Loader Usage Guide

- Use PyPDFLoader for PDFs:
  from langchain.document_loaders import PyPDFLoader
  loader = PyPDFLoader('data/sample_patient.pdf')
  docs = loader.load()

- Use openpyxl for Excel:
  import openpyxl
  wb = openpyxl.load_workbook("data/records.xlsx")
  sheet = wb.active
  for row in sheet.iter_rows(min_row=2, values_only=True):
      print(row)
