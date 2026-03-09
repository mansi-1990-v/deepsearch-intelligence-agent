import os
from dotenv import load_dotenv
from skills import AgentSkills

load_dotenv()

def main():
    print("Welcome to the Web-Connected Multi-Agent AI System")
    skills = AgentSkills()
    
    # Example usage:
    # 1. Index a site
    # skills.search_and_index("https://docs.firecrawl.dev")
    
    # 2. Query the system
    # response = skills.query_knowledge_base("How to use Firecrawl?")
    # print(response)
    
    print("System initialized. Please update .env with your API keys to start.")

if __name__ == "__main__":
    main()
