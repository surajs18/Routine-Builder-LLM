"""
Performance & Results theme module.
Uses LiteLLM with Ollama models.
"""

from tools.litellm_ollama import query_ollama
from tools.file_reader import read_file


def run_performance_module():
    """
    Run the performance & results understanding module.
    Analyzes user's performance Q&A history and provides personalized execution plan.
    """
    qna = read_file("history/performance_qna.txt")
    prompt = read_file("prompts/performance_understanding.txt")
    full_prompt = f"User interaction:\n {qna}\n\n{prompt}"

    print("\n📌 Running: UNDERSTAND PERFORMANCE & RESULTS\n")
    response = query_ollama(full_prompt)
    print(response)


def ask_performance_question():
    """
    Generate diagnostic questions for performance assessment.
    """
    question = read_file("prompts/performance_question_generate.txt")

    print("\n📌 PERFORMANCE & RESULTS QUESTIONS\n")
    response = query_ollama(question)
    print(response)
