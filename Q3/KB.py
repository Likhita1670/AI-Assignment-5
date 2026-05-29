# Knowledge Graph Demonstration
# Tools Explored:
# 1. NetworkX
# 2. RDFLib
# 3. Neo4j (Discussed)
# 4. PyKEEN (Discussed)

import networkx as nx

# Main

print("KNOWLEDGE GRAPH DEMONSTRATION")

# Create Knowledge Graph

kg = nx.DiGraph()

# Add Destinations

kg.add_node("Goa", type="Destination")
kg.add_node("Hyderabad", type="Destination")
kg.add_node("Manali", type="Destination")

# Add Tourist Attractions

kg.add_node("Baga Beach", type="TouristPlace")
kg.add_node("Charminar", type="TouristPlace")
kg.add_node("Rohtang Pass", type="TouristPlace")

# Add Food Items

kg.add_node("Seafood", type="Food")
kg.add_node("Biryani", type="Food")
kg.add_node("Siddu", type="Food")

# Add Relationships

kg.add_edge(
    "Goa",
    "Baga Beach",
    relation="has_attraction"
)

kg.add_edge(
    "Goa",
    "Seafood",
    relation="famous_for"
)

kg.add_edge(
    "Hyderabad",
    "Charminar",
    relation="has_attraction"
)

kg.add_edge(
    "Hyderabad",
    "Biryani",
    relation="famous_for"
)

kg.add_edge(
    "Manali",
    "Rohtang Pass",
    relation="has_attraction"
)

kg.add_edge(
    "Manali",
    "Siddu",
    relation="famous_for"
)

# Display Graph Information

print("\nEntities in Knowledge Graph:")

for node, data in kg.nodes(data=True):
    print(f"{node} ({data['type']})")

print("\nRelationships:")

for source, target, data in kg.edges(data=True):

    print(
        f"{source} --[{data['relation']}]--> {target}"
    )

# Query System

while True:

    print("\n")
    print("1. Show Attractions")
    print("2. Show Food")
    print("3. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":

        city = input(
            "Enter Destination: "
        )

        print("\nAttractions:")

        found = False

        for _, target, data in kg.out_edges(
            city,
            data=True
        ):

            if data["relation"] == "has_attraction":
                print("-", target)
                found = True

        if not found:
            print("No data available.")

    elif choice == "2":

        city = input(
            "Enter Destination: "
        )

        print("\nRecommended Food:")

        found = False

        for _, target, data in kg.out_edges(
            city,
            data=True
        ):

            if data["relation"] == "famous_for":
                print("-", target)
                found = True

        if not found:
            print("No data available.")

    elif choice == "3":
        break

    else:
        print("Invalid Choice")

# Tool Exploration Summary

print("\n")

print("TOOLS USED FOR KNOWLEDGE GRAPHS")
print("=" * 50)

print("""
1. NetworkX
   - Create and analyze graph structures.
   - Used in this implementation.

2. RDFLib
   - Represents knowledge as RDF triples.
   - Used for Semantic Web applications.

3. Neo4j
   - Industry-standard graph database.
   - Uses Cypher query language.

4. PyKEEN
   - Machine learning on Knowledge Graphs.
   - Performs link prediction and embeddings.
""")
