"""
Mindset theme module.
Uses LiteLLM with Ollama models.
"""

from tools.litellm_ollama import query_ollama
from tools.file_reader import read_file


def run_mindset_module():
    """
    Run the mindset understanding module.
    Analyzes user's mindset Q&A history and provides personalized growth plan.
    """
    qna = read_file("history/mindset_qna.txt")
    prompt = read_file("prompts/mindset_understanding.txt")
    full_prompt = f"User interaction:\n {qna}\n\n{prompt}"

    print("\n📌 Running: UNDERSTAND MINDSET\n")
    response = query_ollama(full_prompt)
    print(response)


def ask_mindset_question():
    """
    Generate diagnostic questions for mindset assessment.
    """
    question = read_file("prompts/mindset_question_generate.txt")

    print("\n📌 MINDSET QUESTIONS\n")
    response = query_ollama(question)
    print(response)
