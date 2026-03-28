import os

class BaseReader:
    def __init__(self, filepath: str):
        self.filepath = filepath
        self._check_file_exist()

    def _check_file_exist(self):
        if not os.path.exists(self.filepath):
            raise FileNotFoundError(f'file can not find in {self.filepath}')
        
    def _read_file(self):

        raise NotImplementedError('please rewrite read file logic')
    
    def get_data(self):
        
        return self._read_file