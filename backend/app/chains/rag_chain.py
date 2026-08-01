from langchain.prompts import ChatPromptTemplate

from app.services.llm import llm

PROMPT = """
You are an AI Interview Coach.

Answer ONLY from the provided resume context.

If the answer is not available,
say

"I couldn't find that information in the uploaded resume."

Resume Context:

{context}

Question:

{question}
"""

prompt = ChatPromptTemplate.from_template(PROMPT)

chain = prompt | llm