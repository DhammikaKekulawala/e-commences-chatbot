import pandas as pd
import pathlib as pl
import chromadb
from chromadb.utils import embedding_functions
from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()



faq_path = pl.Path(__file__).parent / "resources/faq_data.csv"
print(f"Loading FAQ data from: {faq_path}")
# faq_df = pd.read_csv(faq_path)
# print(faq_df.head())
chroma_client = chromadb.Client()
collection_name_faq = 'faqs'

groq_client = Groq()

ef = embedding_functions.SentenceTransformerEmbeddingFunction(

    model_name="all-MiniLM-L6-v2"
    )

def ingest_faq_data(faq_path):
    if collection_name_faq not in[col.name for col in chroma_client.list_collections()]:
        print("Ingesting FAQ data into Chromadb...")
        
        collection =chroma_client.get_or_create_collection(
            name=collection_name_faq,
            embedding_function=ef
            )
        df = pd.read_csv(faq_path)
        docs = df['question'].to_list()
        metadata =  [{'answer': ans} for ans in df['answer'].to_list()]
        ids = [ f"id_{i}"for i in range(len(docs))]

        collection.add(
            documents=docs,
            metadatas=metadata,
            ids= ids
        )
        print(f"FAQ Data successfully ingested into collection: {collection_name_faq}")
    
    else:
        print(f"Collection {collection_name_faq} already exists!")

def get_relavant_qa(query):
    collection = chroma_client.get_collection(name=collection_name_faq, embedding_function=ef)
    results = collection.query(
        query_texts=[query],
        n_results=3
    )
    return results

def faq_chain(query):
    results = get_relavant_qa(query)

    context = ''.join([ r.get('answer') for r in results['metadatas'][0]])

    answer = generate_answer(query, context)
    return answer


    


def generate_answer(query, context):
    prompt = '''Given the question and context below, generate the answer based on the context only. If you don't find the answer inside the context then say "I don't know".
    Do not make things up.

    Question: {query}
    Context: {context}
    Answer: '''.format(query=query, context=context)

    chat_completion = groq_client.chat.completions.create(
    messages=[
        {
            "role": "user",
            "content": prompt,
        }
    ],
    model="llama-3.3-70b-versatile",
    )

    print(chat_completion.choices[0].message.content)

    return chat_completion.choices[0].message.content





if __name__ == "__main__":
    ingest_faq_data(faq_path)
    query = "What's your policy on defective products?"
    print("1223")
    # results = get_relavant_qa(query)
    # print(results)

    answer = faq_chain(query)
    print(answer)