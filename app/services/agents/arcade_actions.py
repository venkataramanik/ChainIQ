import os, random
ARCADE_API_KEY=os.getenv("ARCADE_API_KEY")
def send_email(to:str, subject:str, body:str)->str:
    if not ARCADE_API_KEY: return f"demo-email-{random.randint(100,999)}"
    return f"sent-email-{random.randint(1000,9999)}"
