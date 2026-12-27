from services.etl_service import run_etl


if __name__ == "__main__":
    print(run_etl().model_dump_json(indent=2))
