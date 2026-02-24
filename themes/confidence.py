"""
Confidence & Imposter Syndrome theme module.
Uses LiteLLM with Ollama models.
"""

from tools.litellm_ollama import query_ollama
from tools.file_reader import read_file


def run_confidence_module():
    """
    Run the confidence understanding module.
    Analyzes user's confidence Q&A history and provides personalized insights.
    """
    qna = read_file("history/confidence_qna.txt")
    prompt = read_file("prompts/confidence_understanding.txt")
    full_prompt = f"User interaction:\n {qna}\n\n{prompt}"

    print("\n📌 Running: UNDERSTAND CONFIDENCE & IMPOSTER SYNDROME\n")
    response = query_ollama(full_prompt)
    print(response)


def ask_confidence_question():
    """
    Generate diagnostic questions for confidence assessment.
    """
    question = read_file("prompts/confidence_question_generate.txt")

    print("\n📌 CONFIDENCE & IMPOSTER SYNDROME QUESTIONS\n")
    response = query_ollama(question)
    print(response)
