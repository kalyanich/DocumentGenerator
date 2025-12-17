import os

from langchain_openai import ChatOpenAI
from langchain.schema import HumanMessage

class GenAIUtils:
  # Utility class for GenAI operations

  def __init__(self):
    if os.getenv("OPENAI_API_KEY") is None:
      print("OPENAI_API_KEY not found")
      raise

  if os.getenv("OPENAI_API_KEY") is None:
      print("OPENAI_API_KEY not found")
      raise

  if os.getenv("OPENAI_API_KEY") is None:
      print("OPENAI_API_KEY not found")
      raise
