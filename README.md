# 🧠 DeepSearch Intelligence Agent

**DeepSearch** is a multi-agent AI system designed to crawl, index, and analyze web content with surgical precision. Using **FireCrawl** for web intelligence and **Supabase** for high-performance vector retrieval (RAG), it delivers strategic insights from any URL.

## 🚀 Features
- **Intelligent Crawler**: Powered by FireCrawl, it bypasses JS-heavy walls to extract clean markdown.
- **Semantic Brain**: Uses OpenAI embeddings and Supabase's `pgvector` for instant knowledge retrieval.
- **Multi-Agent Orchestration**: A Planner/Executor hierarchy that breaks down complex research tasks.

## 🛠️ Setup (Easiest Method)
1. Run `python easy_setup.py` to install dependencies.
2. Add your keys to the `.env` file.
3. Apply the SQL schema to Supabase using `schema.sql`.
4. Run `python run_demo.py` to start the agent!

## 🧩 Architecture
- `crawler.py`: Web scraping engine.
- `embeddings.py`: Semantic vector generation.
- `supabase_client.py`: Vector database management.
- `agents.py`: AI Reasoning and planning logic.
- `skills.py`: Tool definitions for the agents.
