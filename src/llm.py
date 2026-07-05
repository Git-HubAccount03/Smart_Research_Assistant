"""
Ollama LLM
"""

from langchain_ollama import OllamaLLM

from config import *


class LocalLLM:

    def __init__(self):

        print("Loading Ollama Model...")

        self.model = OllamaLLM(
            model=LLM_MODEL
        )

        print("Model Loaded.")

    def generate(self, prompt):

        return self.model.invoke(prompt)