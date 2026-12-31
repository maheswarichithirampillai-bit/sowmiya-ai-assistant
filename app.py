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
            "content": "You are Sowmiya AI, a helpful, friendly and intelligent AI assistant. Answer questions clearly and accurately. Support English and Tamil."
        }
    ]

    for item in history:
        if item.get("role") in ["user", "assistant"]:
            messages.append({
                "role": item["role"],
                "content": item["content"]
            })

    messages.append({
        "role": "user",
        "content": message
    })

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=messages
    )

    return response.choices[0].message.content


css = """
body, .gradio-container {
    background: #f7f2ff !important;
}
.gradio-container {
    color: #392653 !important;
}
h1 {
    color: #7042a5 !important;
    text-align: center;
}
button {
    border-radius: 14px !important;
}
footer {
    display: none !important;
}
"""

with gr.Blocks(
    theme=gr.themes.Soft(
        primary_hue="purple",
        secondary_hue="purple",
        neutral_hue="slate"
    ),
    css=css,
    title="Sowmiya AI Assistant"
) as demo:

    gr.Markdown("# 💜 Sowmiya AI Assistant")
    gr.Markdown("### Your friendly AI assistant")

    chatbot = gr.Chatbot(
        height=450,
        layout="bubble"
    )

    message = gr.Textbox(
        placeholder="Type your message here...",
        show_label=False
    )

    with gr.Row():
        send = gr.Button("Send 💜", variant="primary")
        clear = gr.Button("Clear Chat")

    send.click(
        chat,
        inputs=[message, chatbot],
        outputs=[chatbot]
    ).then(
        lambda: "",
        outputs=message
    )

    message.submit(
        chat,
        inputs=[message, chatbot],
        outputs=[chatbot]
    ).then(
        lambda: "",
        outputs=message
    )

    clear.click(
        lambda: ([], ""),
        outputs=[chatbot, message]
    )

demo.launch(
    server_name="0.0.0.0",
    server_port=7860
)
