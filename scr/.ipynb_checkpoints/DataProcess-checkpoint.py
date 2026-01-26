import re
import pandas as pd
import ollama

class CleanData:
    def __init__(self, data: pd.DataFrame, model_embed: str = 'bge-m3'):
        #Data มี คอลัม 'Category' เเละ 'Resume'
        self.data = pd.read_csv(r'../Data/UpdatedResumeDataSet.csv')
        self.model_embed = model_embed
    def clean_text(self) -> str:
        text = self.data['Resume']
        def remove_special_characters(text = text):
            text = re.sub(r'\s+', ' ', text)
            text = re.sub(r'[^a-zA-z0-9\s]', '', text)
            return text
        self.data['Resume'] = self.data['Resume'].apply(remove_special_characters)
        return self
    def embed_text(self):
        
    def get_data(self):
        return self.data
    
if __name__ == '__main__':
    clean = CleanData(data=None)
    data = clean.clean_text().get_data()
    print(data.head())



