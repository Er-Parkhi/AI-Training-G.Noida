from demo_database import create_demo_database


def main() -> None:
    database = create_demo_database()
    print(f"Demo database created at: {database.database_path}")


if __name__ == "__main__":
    main()