import pandas as pd
import matplotlib.pyplot as plt
import os


def load_data(filepath):

    ext = os.path.splitext(filepath)[1].lower()

    if ext == ".csv":

        try:
            df = pd.read_csv(filepath)

        except UnicodeDecodeError:
            df = pd.read_csv(
                filepath,
                encoding="latin1"
            )

    elif ext == ".xlsx":

        df = pd.read_excel(
            filepath,
            engine="openpyxl"
        )

    else:

        raise ValueError(
            "Only CSV and XLSX files are supported"
        )

    return df


def basic_info(df):

    return {
        "rows": int(df.shape[0]),
        "columns": int(df.shape[1]),
        "missing": int(df.isnull().sum().sum()),
        "duplicates": int(df.duplicated().sum())
    }


def save_histograms(df):

    chart_folder = os.path.join(
        "static",
        "charts"
    )

    os.makedirs(
        chart_folder,
        exist_ok=True
    )

    numeric_cols = df.select_dtypes(
        include="number"
    ).columns

    images = []

    for col in numeric_cols:

        try:

            plt.figure(figsize=(6, 4))

            plt.hist(
                df[col].dropna(),
                bins=10
            )

            plt.title(col)

            filename = (
                str(col)
                .replace(" ", "_")
                + ".png"
            )

            save_path = os.path.join(
                chart_folder,
                filename
            )

            plt.savefig(save_path)

            plt.close()

            images.append(
                f"charts/{filename}"
            )

            print(
                "Saved Chart:",
                save_path
            )

        except Exception as e:

            print(
                "Chart Error:",
                col,
                e
            )

    return images