import os
import pandas as pd
import subprocess

# ==========================================
# FIX WINDOWS UTF-8 ENCODING ISSUE
# ==========================================

os.environ["PYTHONIOENCODING"] = "utf-8"


# ==========================================
# CSV FILE PATH
# ==========================================

CSV_PATH = "your_data.csv"   # Replace with your CSV filename


# ==========================================
# LOAD CSV
# ==========================================

try:
    df = pd.read_csv(CSV_PATH, encoding="utf-8")

    print("\n===================================")
    print("CSV Loaded Successfully!")
    print("===================================")

except FileNotFoundError:

    print(f"\nError: File '{CSV_PATH}' not found.")
    exit(1)

except Exception as e:

    print(f"\nError reading CSV: {e}")
    exit(1)


# ==========================================
# CREATE DATA CONTEXT
# ==========================================

def dataframe_context(dataframe, max_rows=10):

    context = ""

    # Column Names
    context += f"Columns:\n{list(dataframe.columns)}\n\n"

    # Data Types
    context += f"Data Types:\n{dataframe.dtypes.to_dict()}\n\n"

    # Sample Data
    context += f"Sample Rows (First {max_rows} Rows):\n"
    context += dataframe.head(max_rows).to_csv(index=False)

    return context


csv_context = dataframe_context(df)


# ==========================================
# AI CSV ANALYST LOOP
# ==========================================

print("\n===================================")
print("       AI CSV ANALYST")
print("===================================")
print("Type 'exit' to quit\n")


while True:

    # User Question
    user_input = input("Ask a question about the CSV: ")

    # Exit Condition
    if user_input.strip().lower() == "exit":

        print("\nGoodbye!")
        break

    # Prompt
    prompt = f"""
You are an expert AI CSV analyst.

Below is the CSV dataset context.

{csv_context}

User Question:
{user_input}

Instructions:
- Analyze the CSV carefully
- Give concise answers
- Use actual values from the dataset
- If calculation is needed, calculate correctly

Answer:
"""

    # ==========================================
    # CALL OLLAMA
    # ==========================================

    try:

        result = subprocess.run(
            ["ollama", "run", "tinyllama"],
            input=prompt,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="ignore"
        )

        # Get Model Output
        answer = result.stdout.strip()

        # Empty Response Check
        if not answer:

            print("\nNo response received from model.")

            if result.stderr:
                print("\nError:")
                print(result.stderr)

        else:

            print("\n===================================")
            print("AI RESPONSE")
            print("===================================")
            print(answer)
            print()

    except Exception as e:

        print(f"\nUnexpected Error: {e}")