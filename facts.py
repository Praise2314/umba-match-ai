import chromadb
client = chromadb.Client() #client is the object that allows you to interact with the database
collection = client.create_collection(name ="skincare")
collection.add( documents=["Retinol speeds up skin renewal and helps with fine lines. Use it at night only and wear sunscreen in the day.", "Vitamin C brightens skin and fades dark spots. Use it in the morning.", "Benzoyl peroxide kills acne bacteria. Don't use it with retinol or vitamin C."],
    ids=["retinol", "vitamin_c", "benzoyl_peroxide"])
results = collection.query( query_texts=["What helps with pimples?"],
    n_results=1)
print(results["documents"])