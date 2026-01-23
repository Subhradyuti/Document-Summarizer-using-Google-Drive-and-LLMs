import os
import pandas as pd

OUTPUT_DIR = "output"
CSV_PATH = os.path.join(OUTPUT_DIR, "summaries.csv")


def generate_csv(results: list[dict]) -> str:
    if not results:
        # Create empty file so download doesn't 404
        pd.DataFrame(columns=["file_name", "summary"]).to_csv(CSV_PATH, index=False)
        return CSV_PATH

    df = pd.DataFrame(results)
    df.to_csv(CSV_PATH, index=False)
    return CSV_PATH