from deepsearch_crawler import DeepSearchCrawler
from supabase_client import SupabaseService
from embeddings import EmbeddingService

class AgentSkills:
    def __init__(self):
        print("[DEBUG] Initializing AgentSkills...")
        self.crawler = DeepSearchCrawler()
        self.supabase = SupabaseService()
        self.embeddings = EmbeddingService()

    def search_and_index(self, url: str):
        """Scrape a URL and index it in Supabase."""
        print(f"[DEBUG] Scraping {url} via execute_scrape...")
        scrape_result = self.crawler.execute_scrape(url)
        
        # Handle different return types (dict or Document object)
        if isinstance(scrape_result, dict):
            content = scrape_result.get('markdown', '')
        else:
            # Handle Document object from newer SDKs
            content = getattr(scrape_result, 'markdown', '') or scrape_result.get('markdown', '')
        
        if content:
            print(f"[DEBUG] Generating embedding for content from {url}...")
            embedding = self.embeddings.get_embedding(content)
            print(f"[DEBUG] Indexing content in Supabase...")
            self.supabase.insert_document(
                content=content,
                embedding=embedding,
                metadata={"url": url}
            )
            return f"Successfully indexed {url}"
        return f"Failed to get content from {url}"

    def query_knowledge_base(self, query: str):
        """Search the indexed knowledge base for a query."""
        print(f"Searching knowledge base for: {query}")
        query_embedding = self.embeddings.get_embedding(query)
        results = self.supabase.search_documents(query_embedding)
        return results
