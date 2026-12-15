import json
import chromadb

with open("notes.json", "r") as f:
    library = json.load(f)
client = chromadb.PersistentClient(path="umba_db") #client is the object that allows you to interact with the database
collection = client.get_or_create_collection(name ="skincare")
collection.upsert( documents=list(library.values()),
    ids=list(library.keys()))


def find_notes(question):
    results = collection.query(query_texts=[question], n_results=3)
    return results["documents"][0]
print(find_notes("What calms redness?"))