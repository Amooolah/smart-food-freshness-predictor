
from pathlib import Path
import pandas as pd

file = Path("data/raw/FruitData.xlsx")

if not file.exists():
    print("لم يتم العثور على الملف!")
    print("الملفات الموجودة داخل data/raw:")
    for item in Path("data/raw").glob("*"):
        print(item.name)
else:
    sheets = ["OneTimeInput", "Decay Profile", "Ks_Temp"]

    for sheet in sheets:
        print("\n" + "=" * 50)
        print("Sheet:", sheet)

        df = pd.read_excel(file, sheet_name=sheet)

        print("Columns:")
        print(df.columns.tolist())

        print("\nFull Data:")
        print(df.to_string(index=False))
