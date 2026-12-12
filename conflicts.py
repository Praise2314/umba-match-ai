#The Guard: checks with skincare ingredient clash
clashes = ["retinol", "glycolic acid"],["retinol", "benzoyl peroxide"],["vitamin c" , "benzoyl peroxide"]

def find_clashes(shelf):
    for pair in clashes:
        if pair[0] in shelf and pair[1] in shelf:
            print("warning: ", pair[0], "and", pair[1], "should not be used together")

answer = input("What products are on your shelf?")
shelf = answer.split(",") # split cuts the text at each comma and turns it into a list
clean_shelf = []
for item in shelf:
    clean_shelf.append(item.strip().lower())
find_clashes(clean_shelf)