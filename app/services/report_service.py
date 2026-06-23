import os
import pandas as pd

OUTPUT_DIR = "output"
CSV_PATH = os.path.join(OUTPUT_DIR, "summaries.csv")


def generate_csv(results: list[dict]) -> str:
    if not results:
        # Create empty file so download doesn't 404
        pd.DataFrame(columns=["file_name", "file_link", "summary"]).to_csv(CSV_PATH, index=False)
        return CSV_PATH

    # Reorder columns to put link after file_name
    df = pd.DataFrame(results)
    
    # Select and reorder columns
    if 'file_link' in df.columns:
        df = df[["file_name", "file_link", "summary"]]
    
    df.to_csv(CSV_PATH, index=False)
    return CSV_PATH