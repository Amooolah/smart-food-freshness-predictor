
import pandas as pd
from pathlib import Path

# قراءة البيانات الأصلية
df = pd.read_csv("data/raw/Dataset.csv")

# توحيد التصنيفات
df["Class"] = df["Class"].str.strip().str.upper()

# إزالة السجلات المكررة
df_clean = df.drop_duplicates().copy()

# إنشاء مجلد البيانات المعالجة إذا لم يكن موجودًا
Path("data/processed").mkdir(parents=True, exist_ok=True)

# حفظ البيانات النظيفة
df_clean.to_csv(
    "data/processed/cleaned_dataset.csv",
    index=False
)

# عرض النتائج
print("DATA CLEANING COMPLETED")
print("-----------------------")
print("Original rows:", len(df))
print("Clean rows:", len(df_clean))
print("Removed duplicates:", len(df) - len(df_clean))

print("\nClass Distribution:")
print(df_clean["Class"].value_counts())

print("\nFruit Distribution:")
print(df_clean["Fruit"].value_counts())

print("\nSaved successfully!")
