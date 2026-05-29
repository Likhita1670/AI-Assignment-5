# AI Based Travel Planner using Knowledge Base and Expert System

destinations = [
    {
        "name": "Goa",
        "type": "Beach",
        "foods": ["Seafood", "Fish Curry", "Prawn Fry"],
        "budget": 15000,
        "rating": 4.8,
        "places": [
            "Baga Beach",
            "Calangute Beach",
            "Fort Aguada",
            "Dudhsagar Falls"
        ]
    },

    {
        "name": "Hyderabad",
        "type": "Historical",
        "foods": ["Biryani", "Haleem", "Double Ka Meetha"],
        "budget": 10000,
        "rating": 4.6,
        "places": [
            "Charminar",
            "Golconda Fort",
            "Ramoji Film City",
            "Salar Jung Museum"
        ]
    },

    {
        "name": "Delhi",
        "type": "Historical",
        "foods": ["Butter Chicken", "Paratha", "Chole Bhature"],
        "budget": 12000,
        "rating": 4.5,
        "places": [
            "India Gate",
            "Red Fort",
            "Qutub Minar",
            "Lotus Temple"
        ]
    },

    {
        "name": "Manali",
        "type": "Hill Station",
        "foods": ["Trout Fish", "Siddu", "Local Cuisine"],
        "budget": 8000,
        "rating": 4.7,
        "places": [
            "Solang Valley",
            "Rohtang Pass",
            "Hadimba Temple",
            "Mall Road"
        ]
    },

    {
        "name": "Jaipur",
        "type": "Cultural",
        "foods": ["Dal Baati Churma", "Laal Maas", "Ghewar"],
        "budget": 9000,
        "rating": 4.6,
        "places": [
            "Hawa Mahal",
            "Amber Fort",
            "City Palace",
            "Jantar Mantar"
        ]
    }
]


def calculate_score(destination,
                    interest,
                    food_preference,
                    budget):

    score = 0

    # Rule 1: Interest Matching

    if destination["type"].lower() == interest.lower():
        score += 40

    # Rule 2: Food Preference Matching

    for food in destination["foods"]:
        if food_preference.lower() in food.lower():
            score += 25

    # Rule 3: Budget Assessment

    if destination["budget"] <= budget:
        score += 25

    else:
        difference = destination["budget"] - budget

        if difference <= 3000:
            score += 10

    # Rule 4: Destination Rating

    score += int(destination["rating"] * 2)

    return score


def recommend_destinations(interest,
                           food_preference,
                           budget):

    recommendations = []

    for destination in destinations:

        score = calculate_score(
            destination,
            interest,
            food_preference,
            budget
        )

        recommendations.append(
            (score, destination)
        )

    recommendations.sort(
        reverse=True,
        key=lambda x: x[0]
    )

    return recommendations


def generate_tour_plan(destination, days):

    print("\nPERSONALIZED TOUR PLAN")
    print("=" * 40)

    print("Destination :", destination["name"])
    print("Travel Type :", destination["type"])
    print("Estimated Cost : ₹", destination["budget"])
    print("Rating :", destination["rating"])

    print("\nRecommended Foods:")

    for food in destination["foods"]:
        print("-", food)

    print("\nPlaces to Visit:")

    for place in destination["places"]:
        print("-", place)

    print("\nSuggested Itinerary")

    places = destination["places"]

    for day in range(days):

        if day < len(places):
            print(f"Day {day+1}: Visit {places[day]}")
        else:
            print(f"Day {day+1}: Explore local attractions")


print("AI BASED TRAVEL PLANNER")
print("=" * 40)

name = input("Enter Name: ")

print("\nTravel Interests")
print("Beach")
print("Historical")
print("Hill Station")
print("Cultural")

interest = input("\nEnter Interest: ")

food_preference = input(
    "Preferred Food: "
)

budget = int(
    input("Enter Budget (₹): ")
)

days = int(
    input("Number of Travel Days: ")
)

results = recommend_destinations(
    interest,
    food_preference,
    budget
)

print("\nTOP RECOMMENDATIONS")
print("=" * 40)

for i in range(min(3, len(results))):

    score, destination = results[i]

    print(
        f"{i+1}. {destination['name']} "
        f"(Score: {score})"
    )

choice = int(
    input(
        "\nSelect Destination (1-3): "
    )
)

selected_destination = results[choice - 1][1]

generate_tour_plan(
    selected_destination,
    days
)
