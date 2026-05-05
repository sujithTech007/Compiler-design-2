import pandas as pd

# Step 1: Load data from CSV file
# Make sure tokens.csv is in the same folder
df = pd.read_csv("tokens.csv")

# Step 2: Display input data (for verification)
print("Input Data:\n", df, "\n")

# Step 3: Count total tokens per file
token_count = df.groupby('File')['Token'].count()

# Step 4: Count number of unique lines per file
line_count = df.groupby('File')['Line_Number'].nunique()

# Step 5: Combine results into a DataFrame
result = pd.DataFrame({
    'Token_Count': token_count,
    'Line_Count': line_count
})

# Step 6: Calculate Token Density
result['Token_Density'] = result['Token_Count'] / result['Line_Count']

# Step 7: Define threshold (you can adjust this)
threshold = 2
print("Threshold used:", threshold)

# Step 8: Create Token Heavy Flag
result['Is_Token_Heavy'] = result['Token_Density'] > threshold

# Step 9: Add Complexity Level (Extra Feature)
def classify_complexity(density):
    if density > 3:
        return "High"
    elif density > 2:
        return "Medium"
    else:
        return "Low"

result['Complexity_Level'] = result['Token_Density'].apply(classify_complexity)

# Step 10: Reset index for better display
result = result.reset_index()

# Step 11: Display final result
print("Final Output:\n", result)

# Step 12: Save output to CSV (IMPORTANT for submission)
result.to_csv("output.csv", index=False)

print("\n✅ Output saved successfully as 'output.csv'")