countries = [
    {"name":"Poland", "population":38000000},
    {"name":"Niger", "population":"???"},
    {"name":"USA", "population":30000000000},
    {"name":"Bydgoszcz", "population":1000},
    {"name":"Italy", "population":30000000}
]
print("COUNTRY POPULATION")
for country in countries:
    print(f"{country['name']:<10} {country['population']}")
        