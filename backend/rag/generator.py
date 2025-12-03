from google import genai

client = genai.Client(api_key="AIzaSyD421qj-VvTKe3KRCNJ4mN8XDWNV5OlKs0")

def get_answer(context, question):
    prompt = f"""
Context:
{context}

Question:
{question}

Answer:
"""
    response = client.models.generate_content(
        model="gemini-2.5-pro",
        contents=prompt
    )
    return response.text
