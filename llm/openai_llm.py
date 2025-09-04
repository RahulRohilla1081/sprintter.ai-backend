# import os
# from openai import AzureOpenAI
# from dotenv import load_dotenv  
    
# load_dotenv()

# api_version = "2024-12-01-preview"
# open_ai_llm = AzureOpenAI(
#     api_version=api_version,
#     azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
#     api_key=os.getenv("AZURE_OPENAI_API_KEY"),
# )

# response = open_ai_llm.chat.completions.create(
#     messages=[
#         {
#             "role": "system",
#             "content": "You are a helpful assistant.",
#         },
#         {
#             "role": "user",
#             "content": "I am going to Paris, what should I see?",
#         }
#     ],
#     max_completion_tokens=40000,
#     model=os.getenv("AZURE_OPENAI_MODEL")
# )

import os
from openai import AzureOpenAI
from dotenv import load_dotenv

load_dotenv()

class OpenAILLM:
    api_version = "2024-12-01-preview"
    open_ai_llm = AzureOpenAI(
    api_version=api_version,
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
)

    def invoke(self, messages, max_tokens=40000):
        response = self.open_ai_llm.chat.completions.create(
            model=os.getenv("AZURE_OPENAI_MODEL"),
            messages=messages,
            max_completion_tokens=max_tokens
        )
        if response.choices:
            print("response!")
            return response.choices[0].message.content
        else:
            print("No response received!")
            return None




