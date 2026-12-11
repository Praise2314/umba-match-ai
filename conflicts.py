#The Guard: checks with skincare ingredient clash
clashes = ["Retinol", "Glycolic Acid"],["Retinol", "Benzoyl Peroxide"],["Vitamin C" , "Benzoyl Peroxide"]

def find_clashes(shelf):
    for pair in clashes:
        if pair[0] in shelf and pair[1] in shelf:
            print("warning: ", pair[0], "and", pair[1], "should not be used together")

my_shelf = ["Retinol", "Niacinamide", "Vitamin C", "Glycolic Acid"]
find_clashes(my_shelf)