from openpyxl import load_workbook


def read_excel(file_path):
    """
    Reads an Excel file and returns all text.
    """

    workbook = load_workbook(file_path)

    text = ""

    for sheet in workbook.sheetnames:

        ws = workbook[sheet]

        text += f"\n===== Sheet: {sheet} =====\n"

        for row in ws.iter_rows(values_only=True):

            row_text = ""

            for cell in row:

                if cell is not None:
                    row_text += str(cell) + " "

            text += row_text + "\n"

    return text