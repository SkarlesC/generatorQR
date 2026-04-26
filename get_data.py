
import mysql.connector

def get_connection():
    config = {
        'host': 'localhost',
        'user': 'root',
        'password': '',
        'database': 'db_url',
        'raise_on_warnings': True
    }
    try: 
        connection = mysql.connector.connect(**config)
        return connection
    except mysql.connector.Error as err:
        print(f"Error: {err}")
        return None 
    

def fetch_urls():
  connection = get_connection()

  if connection is None:
   print("No se pudo conectar a la base de datos ")
   return
  
  try: 
    cursor = connection.cursor()

    query = "SELECT * FROM url"

    cursor.execute(query)
    results = cursor.fetchall()
    
    return results
        # print(row)
  except mysql.connector.Error as err:       
        print(f"Error: {err}")
  finally:
      if cursor:
          cursor.close()
      if connection:
          connection.close()

if __name__=="__main__":
    fetch_urls()


