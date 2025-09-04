# import os
# import google.generativeai as genai
# from dotenv import load_dotenv

# load_dotenv()

# class GeminiLLM:
#     def __init__(self):
#         # genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
#         # self.model = os.getenv("GEMINI_MODEL", "gemini-1.5-flash")

#     def invoke(self, messages, max_tokens=1000):
#         # Convert OpenAI-style messages into a single prompt string
#         prompt = "\n".join([f"{msg['role']}: {msg['content']}" for msg in messages])

#         response = genai.GenerativeModel(self.model).generate_content(
#             prompt,
#             generation_config={"max_output_tokens": max_tokens}
#         )
#         return response.text
