import psycopg2
from urllib.parse import urlparse

# Connection string provided
connection_string = "postgresql://neondb_owner:npg_RqBI9U1HlMQz@ep-curly-waterfall-aiias5d8-pooler.c-4.us-east-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require"

try:
    # Parse the connection string
    parsed_url = urlparse(connection_string)
    
    # Extract components
    username = parsed_url.username
    password = parsed_url.password
    hostname = parsed_url.hostname
    port = parsed_url.port
    database = parsed_url.path[1:]  # Remove leading slash
    
    # Connect to the database
    conn = psycopg2.connect(
        host=hostname,
        port=port,
        database=database,
        user=username,
        password=password,
        sslmode='require'
    )
    
    # Create a cursor
    cur = conn.cursor()
    
    # Execute a simple query to test the connection
    cur.execute("SELECT version();")
    db_version = cur.fetchone()
    
    print("Successfully connected to PostgreSQL database!")
    print(f"Database version: {db_version[0]}")
    
    # List tables in the database
    cur.execute("""
        SELECT table_name 
        FROM information_schema.tables 
        WHERE table_schema = 'public'
    """)
    tables = cur.fetchall()
    
    print("\nTables in the database:")
    for table in tables:
        print(f"- {table[0]}")
    
    # Close connections
    cur.close()
    conn.close()
    
    print("\nConnection closed successfully.")
    
except Exception as e:
    print(f"Error connecting to PostgreSQL: {e}")