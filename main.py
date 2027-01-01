import os
import argparse
from dotenv import load_dotenv
from openai import OpenAI



load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")
if not api_key:
    raise RuntimeError("No API key found")

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
)

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
parser.add_argument("enter_prompt", type=str, help="Enter prompt")
args = parser.parse_args()

messages=[{"role":"user","content":args.enter_prompt,}]

def main():
    response = client.chat.completions.create(
        model="openrouter/free",
        messages = messages,
    )

    if response.usage is None:
        raise RuntimeError("Failed API request")
    else:
        if args.verbose:
            print(f"User prompt: {args.enter_prompt}")
            print(f"Prompt tokens: {response.usage.prompt_tokens}")
            print(f"Response tokens: {response.usage.completion_tokens}")
    print(response.choices[0].message.content)


if __name__ == "__main__":
    main()
