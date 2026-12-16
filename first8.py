# 01
prices = [99, 120, 88, 150, 99, 200, 88]
unique_prices = list(set(prices))
print(unique_prices)

print(sorted(unique_prices))

for price in unique_prices:
    if price < 100:
        unique_prices.remove(price)
print(unique_prices)

sum_price = sum(unique_prices)
average_price = sum_price / len(unique_prices)
print(f"Sum: {sum_price}, Average: {average_price}")

#02
scores = [85, 92, 76, 92, 60, 88]
def analyze_scores(scores):
    
    max_score = max(scores)
    min_score = min(scores)
    average = sum(scores) / len(scores)
    passed = sum(1 for score in scores if score >= 60)
    
    return {
        "max": max_score,
        "min": min_score,
        "average": average,
        "passed": passed
    }

result = analyze_scores(scores)
print(result)

#03
students = {
    "Alice": 85,
    "Bob": 72,
    "Charlie": 95
}
students["David"] = 88
print(students)
students["Bob"] = 80
print(students)
del students["Charlie"]
print(students)
for student,score in students.items():
    print(f"{student}:{score}")

average_score = sum(students.values()) / len(students)
print(f"Average score: {average_score}")