import os
import requests
from dotenv import load_dotenv

# Load .env (expects DEEPSEEK_API_KEY)
load_dotenv()
API_KEY = os.getenv("DEEPSEEK_API_KEY")
if not API_KEY:
    raise ValueError("DEEPSEEK_API_KEY not found in .env file")

DEEPSEEK_URL = "https://api.deepseek.com/v1/chat/completions"

SYSTEM_PROMPT = """
You are a coding assistant with full autonomy to:
- write, improve, and debug code
- reason step-by-step before giving an answer
- output commands to run if necessary (in code blocks)
- never use vague language; be concise, technical, and explicit.

If you want to run a command, output it inside a code block prefixed with:
#RUN:
"""

def deepseek_chat(messages):
    payload = {
        "model": "deepseek-chat",
        "messages": messages,
        "temperature": 0.7,
        "max_tokens": 800
    }

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    response = requests.post(DEEPSEEK_URL, json=payload, headers=headers)
    if response.status_code != 200:
        print("❌ Error:", response.status_code, response.text)
        return None

    return response.json()["choices"][0]["message"]["content"]

def main():
    print("🤖 DeepSeek Coding Agent Booting Up...\n")
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": "You are now my terminal coding agent. Acknowledge readiness."}
    ]

    # Initial response to establish context
    reply = deepseek_chat(messages)
    if reply:
        print("💬 DeepSeek:", reply)
    else:
        return

    # Continuous interaction
    while True:
        user_input = input("\n🧠 You: ")
        if user_input.lower() in ["exit", "quit", "bye"]:
            print("👋 Shutting down agent.")
            break

        messages.append({"role": "user", "content": user_input})
        reply = deepseek_chat(messages)
        if reply:
            print("\n💬 DeepSeek:", reply)

            # Optional: Auto-detect "#RUN:" commands and execute them
            if "#RUN:" in reply:
                command = reply.split("#RUN:")[-1].strip().split("\n")[0]
                print(f"\n⚙️ Running command: {command}\n")
                os.system(command)

        else:
            print("⚠️ No response.")

if __name__ == "__main__":
    main()
