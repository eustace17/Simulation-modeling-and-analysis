import random

# Initialize frequencies for 6 phases
frequencies = [0, 0, 0, 0, 0, 0]
total_rolls = 1000

# Perform the simulation
for _ in range(total_rolls):
    num = random.random()  # Generates a float between 0 and 1
    
    # Categorize based on the 1/6 increments (Phases)
    if 0 <= num < 1/6:
        frequencies[0] += 1
    elif 1/6 <= num < 2/6:
        frequencies[1] += 1
    elif 2/6 <= num < 3/6:
        frequencies[2] += 1
    elif 3/6 <= num < 4/6:
        frequencies[3] += 1
    elif 4/6 <= num < 5/6:
        frequencies[4] += 1
    else:  # num is between 5/6 and 1.0
        frequencies[5] += 1

# Display the Results Table
print(f"{'Phase':<10} {'FREQUENCY':<15} {'PERCENTAGE':<10}")
print("-" * 40)

total_percentage = 0
for i in range(6):
    percentage = (frequencies[i] / total_rolls) * 100
    total_percentage += percentage
    print(f"{i+1:<10} {frequencies[i]:<15} {percentage:<10.2f}%")

print("-" * 40)
print(f"{'TOTAL':<10} {total_rolls:<15} {total_percentage:<10.2f}%")