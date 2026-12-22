import pandas
from config.logger import logger
from services.extract_data import extract_data
from services.explore_data import explore_data
from services.clean_data import clean_data
from services.validate_data import validate_data
from services.transform_data import transform_data
from services.save_data import save_data
 
 
# df = extract_data("data/trainees.csv")
# print(f"data loaded{df}")
# output for explore data
#explore_data(df)
# output of clean_data.py
#clean_data(df)
#validate_data(df)
# transform_data(df)
 
def main():
    try:
        logger.info("ETL pipline started")
 
        # step 1. extract raw data
        df = extract_data("data/trainees.csv")
        explore_data(df)
        # 3. clean raw data
        cleaned_df = clean_data(df)
 
        validate_df = validate_data(cleaned_df)
        if validate_df.empty:
           logger.warning("No valid records available.")
           print("No valid records available")
           return
 
        # 5. transform valid data
        transformed_df = transform_data(validate_df)
        # 6. perform data analytics
        # final_df = analyze_data(transformed_df)
 
        # 7.
        save_data(transformed_df)
 
        logger.info("ETL Pipeline completed")
 
        print("\nETL pipeline completed successfully")
 
    except FileNotFoundError:
        logger.exception("CSV file not found")
 
    except Exception as error:
        logger.exception("ETL Pipeline failed")
 
        print("Error:", error)
 
 
# Application starting point
 
if __name__ == "__main__":
    main()
 
 
 
 