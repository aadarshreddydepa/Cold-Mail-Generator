import pandas as pd
import chromadb
import uuid
import os

class Portfolio:
    def __init__(self, file_path="resource/my_portfolio.csv"):
        self.file_path = file_path
        
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"Portfolio file not found at: {file_path}")
        
        self.data = pd.read_csv(file_path)
        
        # Validate CSV structure
        required_columns = ["Techstack", "Links"]
        missing_columns = [col for col in required_columns if col not in self.data.columns]
        if missing_columns:
            raise ValueError(f"CSV missing required columns: {missing_columns}")
        
        self.chroma_client = chromadb.PersistentClient('vectorstore')
        self.collection = self.chroma_client.get_or_create_collection(name="portfolio")

    def load_portfolio(self):
        if not self.collection.count():
            for _, row in self.data.iterrows():
                self.collection.add(
                    documents=row["Techstack"],
                    metadatas={"links": row["Links"]},
                    ids=[str(uuid.uuid4())]
                )

    def query_links(self, skills):
        if not skills:
            return []
        
        result = self.collection.query(query_texts=skills, n_results=2)
        return result.get('metadatas', [])