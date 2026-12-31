import os
import gradio as gr
from openai import OpenAI

client = OpenAI(
    api_key=os.environ.get("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

def chat(message, history):
    messages = [
        {
            "role": "system",
            "content": (
                "You are Sowmiya AI, a helpful and friendly AI assistant. "
                "Answer clearly and accurately in English and Tamil."
            )
        }
    ]

    for item in history:
        if isinstance(item, dict) and item.get("role") in ["user", "assistant"]:
            messages.append({
                "role": item["role"],
                "content": item["content"]
            })

    messages.append({
        "role": "user",
        "content": message
    })

    try:
        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=messages
        )
        return response.choices[0].message.content

    except Exception as e:
        print("AI Error:", str(e))
        return "Sorry! Something went wrong. Please try again."


demo = gr.ChatInterface(
    fn=chat,
    title="💜 Sowmiya AI Assistant",
    description="Welcome! I am Sowmiya AI. How can I help you today?"
)

demo.launch(
    server_name="0.0.0.0",
    server_port=7860
)
