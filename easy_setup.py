import subprocess
import os
import sys

def run_command(command):
    print(f"Running: {command}")
    try:
        subprocess.check_call(command, shell=True)
    except subprocess.CalledProcessError as e:
        print(f"Error: {e}")
        return False
    return True

def setup():
    print("--- Web-Connected AI System: Easy Setup ---")
    
    # 1. Install Dependencies
    print("\n[1/3] Installing dependencies...")
    if not run_command("pip install -r requirements.txt"):
        print("Failed to install dependencies. Please ensure pip is installed.")
        return

    # 2. Environment Setup
    print("\n[2/3] Checking environment...")
    if not os.path.exists(".env"):
        print("Creating .env from template...")
        with open(".env.example", "r") as f:
            content = f.read()
        
        print("\nACTION REQUIRED: Please open the '.env' file and add your API keys.")
        print("Keys needed: OPENAI_API_KEY, FIRECRAWL_API_KEY, SUPABASE_URL, SUPABASE_KEY.")
        
        with open(".env", "w") as f:
            f.write(content)
    else:
        print(".env already exists.")

    # 3. Supabase Reminder
    print("\n[3/3] Final Step: Supabase Schema")
    print("Make sure you have run the 'schema.sql' inside your Supabase SQL Editor.")
    print("\nSetup complete! Once you've added your keys to .env, run 'python run_demo.py'.")

if __name__ == "__main__":
    setup()
