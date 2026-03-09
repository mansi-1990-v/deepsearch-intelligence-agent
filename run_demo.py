import os
from dotenv import load_dotenv
from skills import AgentSkills

def interactive_demo():
    print("--- DEBUG: Starting DeepSearch Demo v2.0 ---")
    load_dotenv()
    
    # Check for keys
    keys = ["OPENAI_API_KEY", "FIRECRAWL_API_KEY", "SUPABASE_URL"]
    missing = [k for k in keys if not os.getenv(k) or "your_" in os.getenv(k)]
    
    if missing:
        print(f"Error: Missing keys: {', '.join(missing)}")
        return

    skills = AgentSkills()
    
    print("\n" + "="*40)
    print("   🧠 DEEPSEARCH INTELLIGENCE AGENT")
    print("="*40)
    print("1. 🔍 Index a URL")
    print("2. 💡 Ask the Strategic Brain")
    print("3. ❌ Exit")
    
    while True:
        choice = input("\nSelect (1-3): ")
        
        if choice == "1":
            url = input("URL: ")
            try:
                result = skills.search_and_index(url)
                print(result)
            except Exception as e:
                print(f"Error indexing: {e}")
        
        elif choice == "2":
            query = input("Ask: ")
            try:
                results = skills.query_knowledge_base(query)
                if not results.data:
                    print("No context in DB.")
                else:
                    for i, item in enumerate(results.data):
                        print(f"\n[{i+1}] Source: {item.get('metadata', {}).get('url')}")
                        print(f"Text: {item['content'][:250]}...")
            except Exception as e:
                print(f"Error: {e}")
                
        elif choice == "3":
            print("Bye!")
            break
        else:
            print("Invalid.")

if __name__ == "__main__":
    interactive_demo()
