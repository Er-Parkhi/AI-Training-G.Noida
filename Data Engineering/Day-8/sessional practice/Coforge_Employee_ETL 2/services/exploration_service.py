from config.logging_config import logger

def explore_data(df,datset_name):

    logger.info(
        f"Exploring datasheet: (dataset_name)"
    )

    print("\nDataset:',dataset_name")

    #1. Display first five records
    print("\n first five records")
    print(df.head())

    #2. Display last five records
    print("\nlast five records")
    print(df.tail())

    #3. display rows and columns
    print("\n dataset shape")
    print(df.shape)

    #4.display dataset info
    print("\ndataset info")
    print(df.info)

    #5. sattistical information
    print("\n statistical info")
    print(df.describe(include="all"))

    #6. display data type
    print("\n data type")
    print(df.dtypes)

    #7 identify missing values
    print("\nDuplicate records")
    print(df[df.duplicated()])
    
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