Week 1 Assignment: Zero-Shot vs Chain-of-Thought Prompting
=========================================================

Objective
---------
The goal of this assignment is to demonstrate the effect of Chain-of-Thought
(CoT) prompting compared to a direct zero-shot prompt, as described in:

Wei et al., "Chain-of-Thought Prompting Elicits Reasoning in Large Language Models"

This script compares model behavior when:
1. Asked to give a direct answer
2. Explicitly prompted to reason step by step

Environment Setup
-----------------
- Python 3.11+
- langchain
- langchain-anthropic
- python-dotenv

An Anthropic API key is stored securely in a `.env` file:

ANTHROPIC_API_KEY=your_key_here

The `.env` file is excluded via `.gitignore`.

Experiment Description
----------------------
The same logic puzzle is sent to the same model twice:

1. Zero-Shot Direct Answer:
   The model is asked to respond without any reasoning instructions.

2. Zero-Shot Chain-of-Thought:
   The model is prompted with "Let's think step by step."

The outputs are printed side-by-side for comparison.

Expected Outcome
----------------
- The direct answer often produces an intuitive but incorrect response.
- The Chain-of-Thought prompt encourages explicit reasoning and produces
  the correct answer.

Conclusion
----------
This experiment demonstrates that prompting models to generate intermediate
reasoning steps significantly improves performance on multi-step reasoning
tasks, even without examples or fine-tuning.
