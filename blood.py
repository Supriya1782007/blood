def check_eligibility(age, weight):
    if 18 <= age <= 65 and weight >= 50:
        return "Eligible for blood donation"
    else:
        return "Not eligible for blood donation"


age = int(input("Enter age: "))
weight = float(input("Enter weight in kg: "))

result = check_eligibility(age, weight)
print(result)