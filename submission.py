import pandas as pd
from engine import get_recommendations

def generate_submission():
    file_name = "Gen_AI Dataset.xlsx"
    print(f"Reading {file_name}...")
    
    try:
        # Attempt 1: Try reading the specific 'Test-Set' sheet
        test_df = pd.read_excel(file_name, sheet_name="Test-Set")
        print("✅ Found 'Test-Set' sheet.")
    except ValueError:
        # Attempt 2: If 'Test-Set' sheet doesn't exist, read the first sheet
        print("⚠️ Sheet 'Test-Set' not found. Reading the first sheet instead...")
        test_df = pd.read_excel(file_name, sheet_name=0)
    except FileNotFoundError:
        print(f"❌ Error: Could not find '{file_name}' in the folder.")
        print("Please move the file to C:\\Users\\HP\\Desktop\\SHL\\")
        return
    except Exception as e:
        print(f"❌ Error reading Excel file: {e}")
        return

    # Check if 'Query' column exists
    if 'Query' not in test_df.columns:
        print(f"❌ Error: The file does not contain a 'Query' column.")
        print(f"Columns found: {test_df.columns.tolist()}")
        return

    submission_data = []
    
    print(f"Generating predictions for {len(test_df)} queries...")
    
    for index, row in test_df.iterrows():
        query = row['Query']
        
        # Get recommendations from your engine
        results = get_recommendations(query, k=10)
        
        for res in results:
            submission_data.append({
                "Query": query,
                "Assessment_url": res.metadata['url']
            })
            
    # Save the final CSV
    sub_df = pd.DataFrame(submission_data)
    sub_df.to_csv("final_submission.csv", index=False)
    print("✅ Success! 'final_submission.csv' created.")

if __name__ == "__main__":
    generate_submission()