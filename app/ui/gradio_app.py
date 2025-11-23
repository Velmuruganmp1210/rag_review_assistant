"""Gradio UI for chatting with the RAG assistant.

Run this module to launch a simple web interface that allows you to ask
questions and receive responses based on the embedded reviews.
"""

from __future__ import annotations

import gradio as gr

from rag_review_assistant.app.rag.chat_with_history import generate_response, get_display_history


def chat_interface(message: str) -> tuple[list[list[str]], gr.Update]:
    """Handle a user message and return updated chat history.

    Parameters
    ----------
    message : str
        The message entered by the user.

    Returns
    -------
    tuple
        A tuple containing the updated display history and a Gradio update
        object to refresh the chatbot component.
    """
    _ = generate_response(message)
    display = get_display_history()
    return display, gr.update(value=display)


def main() -> None:
    """Start the Gradio interface."""
    with gr.Blocks() as demo:
        chatbot = gr.Chatbot(label="Reviews Chatbot", value=get_display_history())
        message = gr.Textbox(label="Your Message", placeholder="Ask me anything!")
        message.submit(chat_interface, inputs=message, outputs=[chatbot, chatbot])
        demo.launch()


if __name__ == "__main__":
    main()