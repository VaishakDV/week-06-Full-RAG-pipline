import anthropic
import os
from dotenv import load_dotenv

load_dotenv()


class Generator:
    def __init__(self):
        self.client = anthropic.Anthropic(
            api_key=os.getenv("ANTHROPIC_API_KEY")
        )

    def generate(self, query, chunks):
        if not chunks:
            return "I couldn't find any relevant information in the documents."

        context = ""
        for i, chunk in enumerate(chunks):
            context += f"\n[Source: {chunk['source']}, Page {chunk['page']}]\n"
            context += chunk["text"] + "\n"

        prompt = f"""Answer the question using ONLY the context provided below.
If the answer is not in the context, say "I don't have enough information to answer this."
Always cite the source and page number when you use information.

Context:
{context}

Question: {query}

Answer:"""

        response = self.client.messages.create(
            model="claude-haiku-4-5-20251001",
            max_tokens=1000,
            messages=[{"role": "user", "content": prompt}]
        )

        return response.content[0].text