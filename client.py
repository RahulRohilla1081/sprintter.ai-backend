# import asyncio
# import sys
# from mcp.client.stdio import stdio_client, StdioServerParameters
# from mcp import ClientSession  # Correct import
# from llm.wrapper import LLMWrapper


# chat = LLMWrapper() 

# messages = [
#     {"role": "system", "content": "You are a helpful assistant."},
#     {"role": "user", "content": "I am going to Paris, what should I see?"},
# ]
# response = chat.invoke(messages, max_tokens=40000)
# print("AI:", response)
# async def basic_mcp_client(server_path: str):
#     params = StdioServerParameters(
#         command=sys.executable,
#         args=[server_path]
#     )

#     async with stdio_client(params) as (read, write):
#         async with ClientSession(read, write) as session:
#             await session.initialize()

#             response = await session.list_tools()
#             print("Available tools:", response.tools)

# if __name__ == "__main__":
#     if len(sys.argv) != 2:
#         print("Usage: python client.py <path_to_mcp_server.py>")
#         sys.exit(1)

#     server_path = sys.argv[1]
#     asyncio.run(basic_mcp_client(server_path))
# client.py
# import asyncio
# from fastmcp import Client, FastMCP

# async def main():
#     # 1. If you're running the server script separately:
#     client = Client("main.py")  # infers stdio transport

#     # 2. Or in-memory mode (mostly for testing):
#     # from server import mcp
#     # client = Client(mcp)

#     async with client:
#         await client.ping()
#         tools = await client.list_tools()
#         print("Tools:", tools)

#         result = await client.call_tool("greet_user", {"name": "Rahul"})
#         print("Response:", result.content[0].text)

# asyncio.run(main())

import asyncio
from fastapi import FastAPI,Request, File, UploadFile, HTTPException
from fastmcp import Client
from contextlib import asynccontextmanager
import os
from datetime import datetime
from kafka_pub_sub.publisher import publish_file_for_transcription
from dotenv import load_dotenv

# Global client
client: Client | None = None
load_dotenv()

@asynccontextmanager
async def lifespan(app: FastAPI):
    global client
    print("App starting...")

    # Start MCP client (change "main.py" to your MCP server script path)
    client = Client("main.py")
    await client.__aenter__()   # opens async context

    yield  # <-- FastAPI app runs while client is alive

    # Shutdown
    print("App shutting down...")
    await client.__aexit__(None, None, None)

app = FastAPI(lifespan=lifespan)

@app.get("/")
async def welcome_user():
    return "Welcome to Sprinter.ai"

@app.post("/upload-recording")
async def upload_recording(uploaded_recording: UploadFile = File(...)):
    # Check if file is empty
    if uploaded_recording is None or uploaded_recording.filename == "":
        raise HTTPException(status_code=400, detail="No video file uploaded")

    # Ensure storage directory exists (create if missing)
    storage_dir = os.path.join(os.getcwd(), os.getenv("STORAGE_DIR", "storage"))
    os.makedirs(storage_dir, exist_ok=True)

    # Generate a unique filename (preserve extension if available)
    ext = os.path.splitext(uploaded_recording.filename)[1] or ".mp4"
    filename = f"video_{datetime.now().strftime('%Y%m%d_%H%M%S')}{ext}"
    file_path = os.path.join(storage_dir, filename)
    target_topic = os.getenv("RECORDING_PUBLISHED_TOPIC", "recording-published-topic")
    publish_file_for_transcription(file_path,target_topic)
    # Save the file
    with open(file_path, "wb") as f:
        f.write(await uploaded_recording.read())

    return {"status": "success", "file_path": file_path}


@app.get("/tools")
async def list_tools():
    tools = await client.list_tools()
    return {"tools": tools}

@app.post("/call/{tool_name}")
async def call_tool(tool_name: str, params: dict):
    result = await client.call_tool(tool_name, params)
    return {
        "response": result.content[0].text if result.content else None,
        "raw": result.model_dump()
    }





