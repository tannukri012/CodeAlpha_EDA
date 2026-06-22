import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# -------------------------
# STEP 1: Dataset create
# -------------------------
data = {
    "Name": ["Tannu", "Riya", "Priya", "Sweksha", "Sakshi"],
    "Marks": [95, 92, 70, 88, 85],
    "Age": [20, 21, 19, 22, 20]
}

df = pd.DataFrame(data)

# -------------------------
# STEP 2: Basic understanding
# -------------------------
print("=== DATA ===")
print(df)

print("\n=== HEAD ===")
print(df.head())

print("\n=== INFO ===")
print(df.info())

print("\n=== DESCRIPTION ===")
print(df.describe())

# -------------------------
# STEP 3: Visualization (Matplotlib)
# -------------------------
plt.figure(figsize=(6,4))
plt.bar(df["Name"], df["Marks"])
plt.title("Student Marks Analysis")
plt.xlabel("Name")
plt.ylabel("Marks")
plt.show()

# -------------------------
# STEP 4: Visualization (Seaborn)
# -------------------------
plt.figure(figsize=(6,4))
sns.barplot(x="Name", y="Marks", data=df)
plt.title("Marks Comparison (Seaborn)")
plt.show()

# -------------------------
# STEP 5: Simple Insight
# -------------------------
print("\n=== INSIGHTS ===")
print("Highest Marks:", df["Marks"].max())
print("Lowest Marks:", df["Marks"].min())
print("Average Marks:", df["Marks"].mean())