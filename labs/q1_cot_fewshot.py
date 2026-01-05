import os
from dotenv import load_dotenv
from langchain_anthropic import ChatAnthropic
from langchain.prompts import FewShotPromptTemplate, PromptTemplate

load_dotenv()

# 1. Define the format for our examples
example_formatter = PromptTemplate(
    input_variables=["bug", "reasoning", "fix"],
    template="Bug: {bug}\nReasoning: {reasoning}\nFix: {fix}"
)

# 2. Provide the 'Few-Shot' Exemplars (Wei et al. Method)
examples = [
    {
        "bug": "List keeps growing across function calls: def add(item, L=[]): L.append(item)",
        "reasoning": "In Python, default arguments are evaluated only once at definition time. The empty list [] is persistent across calls, causing data to 'leak' between executions.",
        "fix": "Use L=None as the default, and initialize L = [] inside the function."
    },
    {
        "bug": "Integer comparison failing: if x is 10: (when x is 10.0)",
        "reasoning": "The 'is' operator checks for identity (memory address), not equality. While small integers might be 'interned' by Python, floats and ints are different objects.",
        "fix": "Use '==' for value comparison instead of 'is'."
    }
]

# 3. Create the Few-Shot Prompt Template
few_shot_prompt = FewShotPromptTemplate(
    examples=examples,
    example_prompt=example_formatter,
    prefix="You are an Elite AI Debugger. Use Chain-of-Thought to analyze bugs based on these examples:",
    suffix="Bug: {input_bug}\nReasoning:",
    input_variables=["input_bug"]
)

# 4. Execute with the 'Broken' Code
llm = ChatAnthropic(model="claude-3-5-sonnet-20241022", temperature=0)
chain = few_shot_prompt | llm

# A complex 'bug' for the model to solve
target_bug = """
for i in range(5):
    funcs = []
    funcs.append(lambda: i)
print([f() for f in funcs]) 
# User expects [0, 1, 2, 3, 4] but gets [4, 4, 4, 4, 4]
"""

response = chain.invoke({"input_bug": target_bug})
print(response.content)