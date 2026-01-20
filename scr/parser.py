from storage import FileHandle
import re
file = FileHandle(file_path = 'Data/UpdatedResumeDataSet.csv')
resumes = file.readfile()
class ResumeParser:
    def __init__(self, resumes=resumes):
        self.resumes = resumes
    def check(self, content):
        patterns = {
            'email': r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9]+\.[a-zA-Z]{2,}',
            'phone': r'[0-9]{10}',
            'name': r'[A-Z][a-z]+[A-Z][a-z]'
        }
        results = []
        for i in self.resumes:
            features = i['feature']
            




    
