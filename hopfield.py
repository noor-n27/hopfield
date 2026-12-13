# HOPFIELD NEURAL NETWORK
# 1. DATABASE:
database = [ [1, 1, 1, 1],[1, 0, 0, 1],[1, 1, 0, 1], [1, 0, 1, 0]]

# 2. BINARY TO BIPOLAR CONVERSION
def binary_to_bipolar(pattern):
    return [1 if bit == 1 else -1 for bit in pattern]
bipolar_database = [binary_to_bipolar(p) for p in database]

# 3. CALCULATE WEIGHT MATRIX
N = len(bipolar_database[0])
weights = []
for i in range(N):
 row = []
 for j in range(N):
    row.append(0)
 weights.append(row)
# Hebbian Learning Rule
for pattern in bipolar_database:
 for i in range(N):
    for j in range(N):
        if i != j:
            weights[i][j] += pattern[i] * pattern[j]

# 4. DISPLAY WEIGHT MATRIX
print("\n-WEIGHT MATRIX")
for row in weights:
 print(row)

# 5. FORWARD PROCESS
def forward_process(pattern):
    new_output = pattern[:]
    for i in range(N):
        net = 0
        for j in range(N):
            net += weights[i][j] * pattern[j]
        if net > 0:
            new_output[i] = 1
        elif net < 0:
            new_output[i] = -1
        else:
            new_output[i] = pattern[i]
    return new_output

# 6. HOPFIELD NETWORK ITERATIONS
def hopfield_network(pattern):
 current = pattern[:]
 for iteration in range(100):
    new_pattern = forward_process(current)
    print("Iteration", iteration + 1, ":", new_pattern)
    if new_pattern == current:
      print("Network Converged!")
      return new_pattern
    current = new_pattern
 print("Maximum iterations reached.")
 return current

# 7. SIMILARITY CALCULATION
def similarity(pattern1, pattern2):
 matching = 0
 for i in range(N):
    if pattern1[i] == pattern2[i]:
        matching += 1
 return (matching / N) * 100

# 8. USER INPUT
print("\n-HOPFIELD NETWORK ")
print("Stored Patterns: 4")
print("Pattern Size: 4 bits")
user_input = input("\nEnter a new binary pattern: ")
# VALIDATE INPUT
if len(user_input) != N or any(bit not in "01" for bit in user_input):
 print("Invalid Input! Enter exactly 4 bits (0 or 1).")
else:
 new_pattern = []
 for bit in user_input:
    new_pattern.append(int(bit))

# 9. CONVERT INPUT TO BIPOLAR
 bipolar_input = binary_to_bipolar(new_pattern)
 print("\nOriginal Binary Input:")
 print(new_pattern)
 print("\nBipolar Input:")
 print(bipolar_input)

 # 10. FORWARD PROCESS
 print("\n-FORWARD PROCESS ")
 final_output = hopfield_network(bipolar_input)

 # 11. CONVERT OUTPUT TO BINARY
 final_binary = [1 if bit == 1 else 0 for bit in final_output]
 print("\n-FINAL OUTPUT ")
 print("Bipolar Output:", final_output)
 print("Binary Output:", final_binary)

 # 12. COMPARE WITH STORED PATTERNS
 print("\n-SIMILARITY RESULTE")
 highest_similarity = -1
 best_match = -1
 for i in range(len(bipolar_database)):
    percentage = similarity(final_output,bipolar_database[i] )
    print( "Pattern", i + 1, "Similarity:", round(percentage, 2), "%" )
    if percentage > highest_similarity:
        highest_similarity = percentage
        best_match = i
#فحص نسبة التشابه
 if highest_similarity >= 75:
     print("Pattern Exists")
 else:
     print("Pattern Does Not Exist")

 # 13. BEST MATCH
 print("\n-BEST MATCH ")
 print("Closest Pattern: Pattern", best_match + 1)
 print("Similarity:", round(highest_similarity, 2), "%")
 print("\n-PROGRAM FINISHED")
