
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# قراءة البيانات النظيفة
df = pd.read_csv("data/processed/cleaned_dataset.csv")

sns.set_theme(style="whitegrid")

# 1. توزيع أنواع المنتجات
plt.figure(figsize=(8, 5))
sns.countplot(data=df, x="Fruit")
plt.title("Distribution of Fruit Types")
plt.xlabel("Fruit")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig("reports/fruit_distribution.png")
plt.show()

# 2. توزيع حالة المنتجات
plt.figure(figsize=(7, 5))
sns.countplot(data=df, x="Class")
plt.title("Good vs Bad Products")
plt.xlabel("Class")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig("reports/class_distribution.png")
plt.show()

# 3. درجة الحرارة حسب حالة المنتج
plt.figure(figsize=(8, 5))
sns.boxplot(data=df, x="Class", y="Temp")
plt.title("Temperature vs Product Condition")
plt.tight_layout()
plt.savefig("reports/temperature_analysis.png")
plt.show()

# 4. الرطوبة حسب حالة المنتج
plt.figure(figsize=(8, 5))
sns.boxplot(data=df, x="Class", y="Humid (%)")
plt.title("Humidity vs Product Condition")
plt.tight_layout()
plt.savefig("reports/humidity_analysis.png")
plt.show()

print("EDA completed successfully!")

# عرض توزيع أنواع المنتجات
print("\nFRUIT DISTRIBUTION")
print(df["Fruit"].value_counts())

# تحليل الرطوبة حسب حالة المنتج
print("\nHUMIDITY ANALYSIS")
print(
    df.groupby("Class")["Humid (%)"]
    .describe()
    .round(2)
)

print("\nAnalysis completed!")