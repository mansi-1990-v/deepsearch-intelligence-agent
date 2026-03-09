import os
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv()

class SupabaseService:
    def __init__(self):
        url = os.getenv("SUPABASE_URL")
        key = os.getenv("SUPABASE_SERVICE_ROLE_KEY") or os.getenv("SUPABASE_ANON_KEY")
        if not url or not key:
            raise ValueError("SUPABASE_URL or SUPABASE_KEY is not set.")
        self.client: Client = create_client(url, key)

    def insert_document(self, content: str, embedding: list, metadata: dict = None):
        """Insert a document with its embedding into the database."""
        data = {
            "content": content,
            "embedding": embedding,
            "metadata": metadata or {}
        }
        return self.client.table("documents").insert(data).execute()

    def search_documents(self, query_embedding: list, threshold: float = 0.5, count: int = 5):
        """Perform a similarity search for documents."""
        rpc_params = {
            "query_embedding": query_embedding,
            "match_threshold": threshold,
            "match_count": count
        }
        return self.client.rpc("match_documents", rpc_params).execute()
