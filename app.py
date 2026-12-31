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
            "content": "You are Sowmiya AI, a helpful, friendly and intelligent AI assistant."
        }
    ]

    messages.extend(history)

    messages.append({
        "role": "user",
        "content": message
    })

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=messages
    )

    return response.choices[0].message.content


demo = gr.ChatInterface(
    fn=chat,
    title="Sowmiya AI Assistant",
    description="Welcome! I am Sowmiya AI. How can I help you today?"
)

demo.launch(
    server_name="0.0.0.0",
    server_port=7860
)
