import requests
import pandas as pd


def download_file(url, filename="employee_data"):
    try:
        print("Downloading file...")

        response = requests.get(url)

        if response.status_code == 200:
            content_type = response.headers.get("Content-Type")

            if content_type and "csv" in content_type:
                filename += ".csv"
            elif content_type and ("excel" in content_type or "spreadsheet" in content_type):
                filename += ".xlsx"
            else:
                filename += ".csv"

            with open(filename, "wb") as f:
                f.write(response.content)

            print("File downloaded successfully")
            return filename
        else:
            print("Failed to download file")
            return None

    except Exception as e:
        print(f"Error during download: {e}")
        return None


def parse_file(filename):
    try:
        print("Parsing file...")

        if filename.endswith(".csv"):
            df = pd.read_csv(filename)
        elif filename.endswith(".xlsx"):
            df = pd.read_excel(filename)
        else:
            print("Unsupported file format")
            return None

        print("File parsed successfully")
        return df

    except Exception as e:
        print(f"Parsing error: {e}")
        return None


def validate_columns(df):
    print("Validating columns...")

    normalized_columns = {col.lower().strip(): col for col in df.columns}

    required_columns = {
        "user id": None,
        "first name": None,
        "last name": None,
        "sex": None,
        "email": None,
        "job title": None,
        "phone": None
    }

    missing = []

    for key in required_columns:
        if key in normalized_columns:
            required_columns[key] = normalized_columns[key]
        else:
            missing.append(key)

    if missing:
        print(f"Missing required columns: {missing}")
        return None

    print("All required columns are present")
    return required_columns


def clean_and_prepare_data(df, column_mapping):
    print("Cleaning data...")

    df_clean = df[[column_mapping[key] for key in column_mapping]]

    df_clean.columns = [
        "user_id",
        "first_name",
        "last_name",
        "sex",
        "email",
        "job_title",
        "phone"
    ]

    df_clean = df_clean.dropna()

    print("Data cleaned successfully")

    return df_clean


def main():
    url = "https://drive.google.com/uc?id=1AWPf-pJodJKeHsARQK_RHiNsE8fjPCVK&export=download"

    file = download_file(url)

    if not file:
        print("Download failed")
        return

    df = parse_file(file)

    if df is None:
        print("Parsing failed")
        return

    column_mapping = validate_columns(df)

    if column_mapping is None:
        print("Column validation failed")
        return

    df_clean = clean_and_prepare_data(df, column_mapping)

    print("\nCleaned Data Preview:")
    print(df_clean.head())

    df_clean.to_csv("cleaned_employee_data.csv", index=False)

    print("\nCleaned data saved as cleaned_employee_data.csv")


if __name__ == "__main__":
    main()