"""
Motivation & Energy theme module.
Uses LiteLLM with Ollama models.
"""

from tools.litellm_ollama import query_ollama
from tools.file_reader import read_file


def run_motivation_energy_module():
    """
    Run the motivation & energy understanding module.
    Analyzes user's motivation Q&A history and provides personalized energy optimization plan.
    """
    qna = read_file("history/motivation_qna.txt")
    prompt = read_file("prompts/motivation_understanding.txt")
    full_prompt = f"User interaction:\n {qna}\n\n{prompt}"

    print("\n📌 Running: UNDERSTAND MOTIVATION & ENERGY\n")
    response = query_ollama(full_prompt)
    print(response)


def ask_motivation_energy_question():
    """
    Generate diagnostic questions for motivation & energy assessment.
    """
    question = read_file("prompts/motivation_question_generate.txt")

    print("\n📌 MOTIVATION & ENERGY QUESTIONS\n")
    response = query_ollama(question)
    print(response)
