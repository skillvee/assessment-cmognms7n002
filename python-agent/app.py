import chainlit as cl
from orchestrator import ToolRegistry
import tools.data_validator # Ensure registration

@cl.on_chat_start
async def start():
    cl.user_session.set("history", [])
    await cl.Message(content="QAgent Copilot listo. ¿En qué puedo ayudarte con tus datos hoy?").send()

@cl.on_message
async def main(message: cl.Message):
    # Core logic for agent orchestration would live here
    await cl.Message(content=f"Procesando consulta: {message.content}").send()