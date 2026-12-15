
from pathlib import Path
import pandas as pd

DATA_FOLDER = Path("data/raw")

files = list(DATA_FOLDER.rglob("*.csv"))
files += list(DATA_FOLDER.rglob("*.xlsx"))
files += list(DATA_FOLDER.rglob("*.xls"))

if not files:
    print("Data files not found.")

for file in files:
    print("\nFile:", file.name)

    try:
        if file.suffix.lower() == ".csv":
            df = pd.read_csv(file)
            print(df.head(15).to_string())

        else:
            excel = pd.ExcelFile(file)
            print("Sheet Names:", excel.sheet_names)

            for sheet in excel.sheet_names:
                print("\nCurrent Sheet:", sheet)

                data = pd.read_excel(
                    file,
                    sheet_name=sheet,
                    header=None
                )

                print("Shape:", data.shape)
                print(data.head(15).to_string(index=False, header=False))

    except Exception as error:
        print("Error:", error)
