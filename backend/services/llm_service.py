from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI()


def answer_question_stream(context, question, sources):
    sources_text = "\n".join(
        f"- {s}" for s in set(sources)
    )

    stream = client.chat.completions.create(
        model="gpt-4o-mini",
        stream=True,
        messages=[
            {
                "role": "system",
                "content": "You are a helpful assistant. Answer ONLY from the provided context."
            },
            {
                "role": "user",
                "content": f"""Context:
{context}

Sources used:
{sources_text}

Question:
{question}

At the end of your answer, list the sources you used."""
            }
        ]
    )

    for chunk in stream:
        delta = chunk.choices[0].delta
        if delta and delta.content:
            yield delta.content