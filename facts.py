import chromadb
client = chromadb.PersistentClient(path="umba_db") #client is the object that allows you to interact with the database
collection = client.get_or_create_collection(name ="skincare")
collection.upsert( documents=[     # 1. Retinol
        "Retinol is a vitamin A ingredient that speeds up skin renewal and helps with fine lines, uneven texture and acne. Use it at night only, start 2 to 3 times a week, and wear sunscreen in the day. Avoid using it on the same night as strong exfoliating acids or benzoyl peroxide. Not recommended during pregnancy.",
        # 2. Vitamin C
        "Vitamin C (ascorbic acid) is an antioxidant that brightens skin, fades dark spots and helps protect against sun damage. Use it in the morning under sunscreen. Keep it away from benzoyl peroxide, which can make it less effective.",
        # 3. Benzoyl peroxide
        "Benzoyl peroxide kills acne bacteria and helps clear pimples. It can dry and irritate skin and can bleach fabrics. Don't use it at the same time as retinol or vitamin C.",
        # 4. Niacinamide
        "Niacinamide (vitamin B3) calms redness, controls oil, shrinks the look of pores and helps fade dark marks. It is gentle and works well with most ingredients, morning or night.",
        # 5. Hyaluronic acid
        "Hyaluronic acid is a hydrator that pulls water into the skin, making it plump and soft. Apply it to damp skin and follow with a moisturiser. It is gentle and suits all skin types.",
        # 6. Glycolic acid
        "Glycolic acid is an AHA exfoliant that removes dead skin cells, smooths texture and brightens dull skin. Use it at night a few times a week and wear sunscreen in the day. Don't use it on the same night as retinol.",
        # 7. Lactic acid
        "Lactic acid is a gentle AHA exfoliant that smooths and brightens skin while also adding hydration. It is a good first acid for sensitive or dry skin. Wear sunscreen in the day.",
        # 8. Salicylic acid
        "Salicylic acid is a BHA exfoliant that gets inside pores to clear blackheads, whiteheads and oily skin. It suits oily and acne-prone skin. Avoid layering it with retinol on the same night if your skin is sensitive.",
        # 9. Azelaic acid
        "Azelaic acid helps with acne, redness and dark marks. It is gentle enough for sensitive skin and can be used morning or night.",
        # 10. Ceramides
        "Ceramides are fats that rebuild the skin barrier and lock in moisture. They help dry, irritated or damaged skin and pair well with retinol and acids to reduce irritation.",
        # 11. Sunscreen
        "Sunscreen (SPF 30 or higher) protects skin from UV damage, dark spots and early ageing. Apply it every morning as the last step and reapply every 2 hours in the sun. It is essential when using retinol, acids or vitamin C.",
        # 12. Bakuchiol
        "Bakuchiol is a plant-based alternative to retinol that helps with fine lines and uneven texture with less irritation. It can be used morning or night and suits sensitive skin.",
        # 13. Peptides
        "Peptides are small proteins that support firmness and help with fine lines. They are gentle and work well in serums and moisturisers, morning or night.",
        # 14. Squalane
        "Squalane is a lightweight oil that moisturises and softens skin without feeling greasy. It suits most skin types, including oily skin.",
        # 15. Glycerin
        "Glycerin is a classic hydrator that draws water into the skin and keeps it soft. It is gentle, common in moisturisers and suits all skin types.",
        # 16. Panthenol
        "Panthenol (vitamin B5) soothes, hydrates and helps the skin barrier heal. It is useful for dry, irritated or sensitive skin.",
        # 17. Centella asiatica
        "Centella asiatica (cica) calms redness and irritation and supports skin healing. It is popular for sensitive and acne-prone skin.",
        # 18. Tranexamic acid
        "Tranexamic acid helps fade dark spots, melasma and post-acne marks. It is gentle and can be used with most ingredients, ideally alongside daily sunscreen.",
        # 19. Alpha arbutin
        "Alpha arbutin brightens skin and fades dark spots and uneven tone. It is gentle and works well with vitamin C and niacinamide.",
        # 20. Kojic acid
        "Kojic acid helps fade dark spots and uneven skin tone. It can irritate sensitive skin, so start slowly and wear sunscreen.",
        # 21. Mandelic acid
        "Mandelic acid is a gentle AHA exfoliant with large molecules that work slowly, making it good for sensitive skin, acne and dark marks. Wear sunscreen in the day.",
        # 22. PHA
        "PHA (polyhydroxy acid, such as gluconolactone) is the gentlest acid exfoliant. It smooths skin and adds hydration with very little irritation, suiting sensitive skin.",
        # 23. Zinc oxide
        "Zinc oxide is a mineral sunscreen filter that protects against UV rays. It is gentle and calming, often chosen for sensitive and acne-prone skin.",
        # 24. Tea tree oil
        "Tea tree oil has antibacterial properties that can help mild acne and spots. Always use it diluted, as it can irritate skin.",
        # 25. Sulfur
        "Sulfur helps dry out pimples and reduce oiliness. It is often used in spot treatments and masks for acne-prone skin.",
        # 26. Adapalene
        "Adapalene is a retinoid for acne that unclogs pores and prevents breakouts. Use it at night, expect some dryness at first, and wear sunscreen. Avoid using it with strong acids on the same night. Not recommended during pregnancy.",
        # 27. Vitamin E
        "Vitamin E (tocopherol) is an antioxidant that moisturises and protects skin. It works especially well with vitamin C, making it more stable and effective.",
        # 28. Allantoin
        "Allantoin soothes and softens skin and helps it recover from irritation. It is very gentle and suits sensitive skin.",
        # 29. Urea
        "Urea hydrates and gently exfoliates, making it good for very dry, rough or flaky skin. Higher strengths are used for thick, rough patches.",
        # 30. Licorice root
        "Licorice root extract calms redness and helps brighten dark spots and uneven tone. It is gentle and suits sensitive skin.",],
    ids=[   "retinol",
        "vitamin_c",
        "benzoyl_peroxide",
        "niacinamide",
        "hyaluronic_acid",
        "glycolic_acid",
        "lactic_acid",
        "salicylic_acid",
        "azelaic_acid",
        "ceramides",
        "sunscreen",
        "bakuchiol",
        "peptides",
        "squalane",
        "glycerin",
        "panthenol",
        "centella_asiatica",
        "tranexamic_acid",
        "alpha_arbutin",
        "kojic_acid",
        "mandelic_acid",
        "pha",
        "zinc_oxide",
        "tea_tree_oil",
        "sulfur",
        "adapalene",
        "vitamin_e",
        "allantoin",
        "urea",
        "licorice_root",])


def find_notes(question):
    results = collection.query(query_texts=[question], n_results=3)
    return results["documents"][0]
print(find_notes("What calms redness?"))