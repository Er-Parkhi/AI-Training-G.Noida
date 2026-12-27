import pandas as pd

from config.logging_config import logger


def explore_data(df, dataset_name):
    logger.info("Exploring dataset: %s", dataset_name)

    print("\nDataset:", dataset_name)

    #1. Display first five records
    print("\nFirst five records")
    print(df.head())

    #2. Display last five records
    print("\nlast five records")
    print(df.tail())

    #3. display rows and columns
    print("\n dataset shape")
    print(df.shape)

    #4.display dataset info
    print("\ndataset info")
    print(df.info())

    #5. sattistical information
    print("\n statistical info")
    print(df.describe(include="all"))

    #6. display data type
    print("\n data type")
    print(df.dtypes)

    #7. identify missing values
    print("\nMissing values")
    print(df.isna().sum())

    #8. identify duplicate records
    print("\n duplicate records")
    print(df[df.duplicated()])

    #9. display unique value
    for column in df.columns:
        print(f"\n Unique VAlues: {column}")
        print(df[column].unique())

    #10. count unique values
    print("\n unique value count")
    print(df.nunique())

    #11. count category-wise records
    for column in df.select_dtypes(include=["object", "string"]).columns:
        print(f"\nValue counts: {column}")
        print(df[column].value_counts(dropna=False))

    #12. display minimum, maximum, and average numeric values
    numeric_columns = df.select_dtypes(include="number").columns
    if len(numeric_columns):
        print("\nMinimum values")
        print(df[numeric_columns].min())
        print("\nMaximum values")
        print(df[numeric_columns].max())
        print("\nAverage values")
        print(df[numeric_columns].mean())


def build_exploration_report(datasets):
    logger.info("Generating data exploration report")
    report_rows = []
    for dataset_name, dataframe in datasets.items():
        report_rows.append({
            "dataset_name": dataset_name,
            "total_records": len(dataframe),
            "missing_values": int(dataframe.isna().sum().sum()),
            "duplicate_records": int(dataframe.duplicated().sum()),
        })
    return pd.DataFrame(report_rows)