import duckdb

print("\n==================================")
print(" RETAIL SALES SQL ANALYSIS OUTPUT ")
print("==================================\n")

# Load the CSV into an in-memory DuckDB table
duckdb.sql("CREATE TABLE retail_sales_clean AS SELECT * FROM read_csv_auto('retail_sales_clean.csv')")

# Read the SQL file
with open('retail_analysis.sql', 'r') as file:
    sql_script = file.read()

# Since the SQL file has multiple queries separated by semicolons
# we will execute them individually for presentation
queries = [q.strip() for q in sql_script.split(';') if q.strip()]

for i, query in enumerate(queries, 1):
    try:
        # Filter out comments at the beginning of the query
        clean_query_lines = [line for line in query.split('\n') if not line.strip().startswith('--')]
        clean_query = '\n'.join(clean_query_lines).strip()
        
        if not clean_query:
            continue
            
        print(f"--- QUERY {i} ---")
        # Print first few lines of the query
        print('\n'.join(clean_query.split('\n')[:3]) + "...\n")
        
        # Execute and print results
        result = duckdb.sql(clean_query).df()
        print(result.head())
        print("\n" + "="*50 + "\n")
        
    except Exception as e:
        print(f"Error executing Query {i}: {e}\n")
