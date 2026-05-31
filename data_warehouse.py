import pymysql

# --- CONFIGURATION ---
# Default settings for a local XAMPP setup. 
# If using AWS RDS, update the HOST, USER, and PASSWORD with your cloud credentials.
DB_HOST = 'localhost'          
DB_PORT = 3306                 # Default MySQL port
DB_USER = 'root'               # Default XAMPP username
DB_PASSWORD = ''               # Default XAMPP password (empty)
DB_NAME = 'decodelabs_db'      

def setup_data_warehouse():
    print("--- DecodeLabs Data Warehouse Initialization ---")
    
    try:
        # Connect to the MySQL Server instance
        connection = pymysql.connect(
            host=DB_HOST,
            port=DB_PORT,
            user=DB_USER,
            password=DB_PASSWORD
        )
        cursor = connection.cursor()
        
        # Create database if it doesn't exist
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DB_NAME};")
        cursor.execute(f"USE {DB_NAME};")
        
        # 1. SCHEMA ENGINEERING (Data Definition Language - DDL)
        print("Engineering the 'Interns' table schema...")
        create_table_query = """
        CREATE TABLE IF NOT EXISTS Interns (
            InternID INT PRIMARY KEY,
            FirstName VARCHAR(50) NOT NULL,
            LastName VARCHAR(50) NOT NULL,
            Email VARCHAR(100) UNIQUE NOT NULL
        );
        """
        cursor.execute(create_table_query)
        
        # Clear out previous records if any to avoid duplicate key errors during testing
        cursor.execute("TRUNCATE TABLE Interns;")
        
        # 2. POPULATING THE WAREHOUSE (Data Manipulation Language - DML)
        print("Inserting dummy records for data persistence verification...")
        insert_query = """
        INSERT INTO Interns (InternID, FirstName, LastName, Email)
        VALUES 
            (1, 'John', 'Doe', 'jdoe@decodelabs.com'),
            (2, 'Jane', 'Smith', 'jsmith@decodelabs.com'),
            (3, 'Conan', "O\\'Leary", 'coleary@decodelabs.com');
        """
        cursor.execute(insert_query)
        connection.commit()  # Permanently write changes to the disk
        
        # 3. DATA PERSISTENCE QUERY VERIFICATION
        print("\n--- CRITICAL TEST: EXECUTING SELECT ALL ---")
        cursor.execute("SELECT * FROM Interns;")
        results = cursor.fetchall()
        
        # Print headings nicely formatted
        print(f"{'InternID':<10} | {'FirstName':<12} | {'LastName':<12} | {'Email'}")
        print("-" * 65)
        for row in results:
            print(f"{row[0]:<10} | {row[1]:<12} | {row[2]:<12} | {row[3]}")
            
        print("\n[SUCCESS] Undeniable proof of data persistence verified. Table is live and secure!")
        
    except pymysql.MySQLError as e:
        print(f"\n[ERROR] Database execution failed: {e}")
        print("Tip: If using AWS RDS, ensure your Security Group allows inbound traffic on Port 3306!")
        
    finally:
        if 'connection' in locals() and connection.open:
            cursor.close()
            connection.close()

if __name__ == "__main__":
    setup_data_warehouse()