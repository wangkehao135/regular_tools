import pandas as pd
from base_reader import BaseReader
class ExcelReader(BaseReader):
    def __init__(self, excelpath, sheetname = None):
        self.excel_path = excelpath
        self.sheet = sheetname
        self.sheetData = self._read_file()
        self.firstRow = self.get_first_row_data()
        self.sheetNames = self.get_all_sheetname()

    def _read_file(self):
        if self.sheet == None:
            print("[Warning]: Sheet name is None,default read all sheet")
        # 不想第一行被当作列名，必须设置header = None
        sheetData = pd.read_excel(self.excel_path,sheet_name=self.sheet,header=None)
        return sheetData

    def get_sheet_data(self):
        if self.sheet == None:
            print("[Warning]: Sheet name is None,default read all sheet")
        # 不想第一行被当作列名，必须设置header = None
        sheetData = pd.read_excel(self.excel_path,sheet_name=self.sheet,header=None)
        return sheetData

    def get_all_sheetname(self):
        excelfile = pd.ExcelFile(self.excel_path)
        sheetnames = excelfile.sheet_names
        return sheetnames
    
    def get_first_row_data(self):
        # special cell data use iloc[0,0]
        if isinstance(self.sheetData,pd.DataFrame):
            self.firstRow = self.sheetData.iloc[0]
        elif isinstance(self.sheetData,dict):
            print('[Warning]: Sheet name is None,first row data default get from first sheet')
            firstSheetName = next(iter(self.sheetData.keys()))
            self.firstRow = self.sheetData[firstSheetName].iloc[0]
        firstRowList=list()
        for i,value in self.firstRow.items():
            if not pd.isna(value):
                firstRowList.append(value)
        return firstRowList

        


    
        

