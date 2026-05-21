from openpyxl import load_workbook
from datetime import datetime


class ExcelUtils:

    file_path = "test_data/login_test_data.xlsx"

    @staticmethod
    def get_row_count():

        workbook = load_workbook(ExcelUtils.file_path)
        sheet = workbook.active

        return sheet.max_row

    @staticmethod
    def read_data(row, column):

        workbook = load_workbook(ExcelUtils.file_path)
        sheet = workbook.active
        value = sheet.cell( row=row,column=column).value
        workbook.close()

        return value

    @staticmethod
    def write_result(row, result):

        workbook = load_workbook(ExcelUtils.file_path)
        sheet = workbook.active

        current_date = datetime.now().strftime("%Y-%m-%d")
        current_time = datetime.now().strftime("%H:%M:%S")


        sheet.cell(row=row,column=5).value = current_date
        sheet.cell(row=row, column=6).value = current_time
        sheet.cell(row=row, column=7 ).value = result

        workbook.save(ExcelUtils.file_path)

        workbook.close()