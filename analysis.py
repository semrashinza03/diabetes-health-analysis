import pandas as pd
import matplotlib.pyplot as plt

print("=" * 50)
print("DIABETES HEALTH DATA ANALYSIS")
print("Semra Choudhry - NYU Biomedical Informatics Application")
print("=" * 50)

# Load the data
print("\nStep 1: Loading dataset...")
df = pd.read_csv('diabetes_binary_health_indicators_BRFSS2015.csv')
print(f"✅ Loaded {len(df)} patient records")

# Show first few rows
print("\nStep 2: First 5 patient records:")
print(df.head())

# Basic statistics
print("\nStep 3: Diabetes prevalence in dataset:")
diabetes_count = df['Diabetes_binary'].sum()
total = len(df)
percentage = (diabetes_count / total) * 100
print(f"Patients with diabetes: {diabetes_count}")
print(f"Total patients: {total}")
print(f"Percentage with diabetes: {percentage:.1f}%")

# BMI analysis
print("\nStep 4: BMI Analysis:")
average_bmi = df['BMI'].mean()
print(f"Average BMI of all patients: {average_bmi:.1f}")

# Compare BMI between diabetes and non-diabetes
bmi_diabetes = df[df['Diabetes_binary'] == 1]['BMI'].mean()
bmi_no_diabetes = df[df['Diabetes_binary'] == 0]['BMI'].mean()
print(f"Average BMI (with diabetes): {bmi_diabetes:.1f}")
print(f"Average BMI (without diabetes): {bmi_no_diabetes:.1f}")

# Create a graph
print("\nStep 5: Creating visualisation...")

# Make a bar chart
categories = ['No Diabetes', 'Diabetes']
bmi_values = [bmi_no_diabetes, bmi_diabetes]

plt.figure(figsize=(8, 5))
plt.bar(categories, bmi_values, color=['lightblue', 'salmon'])
plt.ylabel('Average BMI')
plt.title('Average BMI by Diabetes Status')
plt.ylim(0, 50)

# Add the numbers on top of the bars
plt.text(0, bmi_no_diabetes + 1, f'{bmi_no_diabetes:.1f}', ha='center')
plt.text(1, bmi_diabetes + 1, f'{bmi_diabetes:.1f}', ha='center')

plt.savefig('bmi_diabetes_chart.png', dpi=150)
print("✅ Chart saved as 'bmi_diabetes_chart.png'")

print("\n" + "=" * 50)
print("ANALYSIS COMPLETE!")
print("You have successfully analysed real health data.")
print("=" * 50)