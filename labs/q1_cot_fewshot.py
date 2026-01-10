"""
Week 1 Assignment: Zero-Shot vs Chain-of-Thought Prompting

This script compares:
1. Direct Answer (Zero-Shot)
2. Zero-Shot Chain-of-Thought ("Let's think step by step")

Using the same logic puzzle and the same LLM.
"""

import os
from dotenv import load_dotenv
from langchain_anthropic import ChatAnthropic
from langchain.prompts import PromptTemplate

# --------------------------------------------------
# Environment Setup
# --------------------------------------------------

# Load environment variables from .env
load_dotenv()
the_model = os.getenv("MODEL")
# Initialize Anthropic LLM
llm = ChatAnthropic(
    model=the_model,
    temperature=0
)

# --------------------------------------------------
# Logic Puzzle (Classic Cognitive Reflection Test)
# --------------------------------------------------

question = """
A bat and a ball cost $1.10 in total.
The bat costs $1.00 more than the ball.
How much does the ball cost?
"""

# --------------------------------------------------
# Prompt 1: Direct Answer (Zero-Shot)
# --------------------------------------------------

direct_prompt = PromptTemplate(
    input_variables=["question"],
    template="Question:\n{question}\nAnswer:"
)

# --------------------------------------------------
# Prompt 2: Chain-of-Thought (Zero-Shot CoT)
# --------------------------------------------------

cot_prompt = PromptTemplate(
    input_variables=["question"],
    template="Question:\n{question}\nLet's think step by step."
)

# --------------------------------------------------
# Execute Both Prompts
# --------------------------------------------------

direct_chain = direct_prompt | llm
cot_chain = cot_prompt | llm

direct_response = direct_chain.invoke({"question": question})
cot_response = cot_chain.invoke({"question": question})

# --------------------------------------------------
# Output Comparison
# --------------------------------------------------

print("=" * 60)
print("ZERO-SHOT (DIRECT ANSWER)")
print("=" * 60)
print(direct_response.content)

print("\n" + "=" * 60)
print("ZERO-SHOT CHAIN-OF-THOUGHT")
print("=" * 60)
print(cot_response.content)
