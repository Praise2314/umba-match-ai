#The Guard: checks with skincare ingredient clash
clashes = ["retinol", "glycolic acid"],["retinol", "benzoyl peroxide"],["vitamin c" , "benzoyl peroxide"]

def find_clashes(shelf):
    found = []

    for pair in clashes:
        if pair[0] in shelf and pair[1] in shelf:
            found.append(pair)
    return found

answer = input("What products are on your shelf?")
shelf = answer.split(",") # split cuts the text at each comma and turns it into a list
clean_shelf = []
for item in shelf:
    clean_shelf.append(item.strip().lower())
clashes_found = find_clashes(clean_shelf)
if clashes_found == []:
    print("No clashes found. We're still adding more ingredients to our list.")
else:
    print("Clashes found:", clashes_found)