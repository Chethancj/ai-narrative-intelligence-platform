from graph import graph

query = input("Enter a topic: ")

result = graph.invoke(
    {
        "query": query
    }
)

print("\n")
print("=" * 80)
print(result["final_report"])