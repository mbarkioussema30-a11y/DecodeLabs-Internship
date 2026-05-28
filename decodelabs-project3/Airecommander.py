# Step 1: Dataset
items = {
    "Laptop": "tech",
    "Smartphone": "tech",
    "Football": "sports",
    "Basketball": "sports",
    "Pizza": "food",
    "Burger": "food",
    "Python Book": "education",
    "Math Book": "education"
}

# Step 2: User input
user_input = input("Enter your interests seperated with spaces(tech, sports, food, education): ")

# Step 3: Process input
preferences = user_input.lower().split()

# Step 4: Recommendation logic
recommendations = []

for item, category in items.items():
    if category in preferences:
        recommendations.append(item)

# Step 5: Output
print("\nRecommended items for you:")

if recommendations:
    for r in recommendations:
        print("-", r)
else:
    print("No recommendations found.")