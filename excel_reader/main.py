from Excel_Reader import ExcelReader

if __name__ == "__main__":
    filepath=r"E:\python Program\excel_reader\CA1A_ARTT_Report_MNC_DIALOG_Branch24cw13__2024_cw25A_0617_20240618.xlsx"
    reader = ExcelReader(filepath)
    print(reader.sheetNames)
    print(reader.firstRow)