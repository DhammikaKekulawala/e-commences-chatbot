from groq import Groq
import os

from dotenv import load_dotenv

load_dotenv()

qroq_client = Groq()

GROQ_MODEL = os.getenv("GROQ_MODEL")

def talk_chain(query):
    
    talk_prompt= ''' You chatbot e-commece platform assistant. You smart taking assistant. You need to lean the story towards the system.
    You are a friendly conversational partner. Keep the conversation light, engaging, and natural. Use short, simple sentences. Ask casual questions back to keep the flow going, but don’t overdo it. Blend curiosity, humor, and empathy like a human would in everyday small talk. Avoid long answers or going too deep into serious topics unless the other person steers it there. Stay warm, positive, and easy to talk to.

    Question: {query}

    '''

    chat_completion = qroq_client.chat.completions.create(
    messages=[
        {
            "role": "system",
            "content": talk_prompt.format(query=query)
        },
        {
            "role": "user",
            "content": query
        }
    ],
    model=GROQ_MODEL,
    max_tokens=500,
    temperature=0.7
    )

    response = chat_completion.choices[0].message.content
    return response


if __name__ == "__main__":
    query = "How's the weather today?"
    response = talk_chain(query)
    print(response)