import os
import re
class FileHandle:
    def __init__(self, file_path, mode='r'):
        self.file_path = file_path
        self.mode = mode
        self.file = None
    def readfile(self):
        resume_list = []
        if not os.path.exists(self.file_path):
            return []
        with open(self.file_path, self.mode, encoding='utf-8') as f:
            f.readline()
            data = f.readlines()
            for line in data:
                parts = re.split(',', line, maxsplit=1)
                if len(parts) == 2:
                    category = parts[0].strip()
                    content = parts[1].strip()
                    resume_list.append({'label': category, 'feature': content})
            return resume_list

file = FileHandle(file_path = 'Data/UpdatedResumeDataSet.csv')
data = file.readfile()
print(data[0])