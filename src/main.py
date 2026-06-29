from analytics import load_dataset, query_kpi, get_kpi_names
from utils import setup_logger

# Load dataset and initialize logger
df = load_dataset()
logger = setup_logger()
logger.info("KPI Analytics Application started.")

while True:
    print("\n===== KPI ANALYTICS APPLICATION =====")
    print("1. List Available KPI Names")
    print("2. Query KPI")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        kpis = get_kpi_names(df)

        print("\n===== AVAILABLE KPI NAMES =====")
        for i, kpi in enumerate(kpis, start=1):
            print(f"{i}. {kpi}")

    elif choice == "2":
        kpi = input("Enter KPI Name: ")
        tech = input("Enter Technology: ")
        circle = input("Enter Circle: ")

        logger.info(
            f"Query -> KPI='{kpi}', Technology='{tech}', Circle='{circle}'"
        )

        result = query_kpi(df, kpi, tech, circle)

        if isinstance(result, list):

            if "INVALID_KPI" in result:
                logger.warning("Invalid KPI entered.")
                print("KPI not found. Please select a KPI from the available list.")

            if "INVALID_TECH" in result:
                logger.warning("Invalid Technology entered.")
                print("Technology not found.")

            if "INVALID_CIRCLE" in result:
                logger.warning("Invalid Circle entered.")
                print("Circle not found.")

            if "NO_MATCH" in result:
                logger.warning("No matching record found.")
                print("No data found for the given KPI and Technology.")

        else:
            logger.info(f"Result -> Value={result}")

            print("\n===== RESULT =====")
            print(f"KPI Name   : {kpi}")
            print(f"Technology : {tech.upper()}")
            print(f"Circle     : {circle.upper()}")
            print(f"Value      : {result}")

    elif choice == "3":
        print("\nThank you for using KPI Analytics Application.")
        logger.info("Application closed by user.")
        break

    else:
        print("\nInvalid choice. Please try again.")