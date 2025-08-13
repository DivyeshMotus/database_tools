import psycopg2
from config import *
def create_connection():
    params = game_db_config()
    game_db_conn = psycopg2.connect(**params)
    game_db_cur = game_db_conn.cursor()
    return game_db_conn, game_db_cur

def add_mr_link_to_db(insurance_id, mr_link):
    db_connection, db_cursor = create_connection()
    
    try:
        table_query1 = '''
        INSERT INTO insurance (
            insurance_id,
            medical_records,
            created_at
        ) VALUES (
            %s,
            %s,
            NOW()
        )
        '''

        table_query2 = '''
        UPDATE insurance_fresh 
        SET medical_records = %s
        WHERE insurance_id = %s 
        '''

        db_cursor.execute(table_query1, (insurance_id, mr_link,))     
        db_cursor.execute(table_query2, (mr_link, insurance_id,))
        db_connection.commit()
        
    except Exception as e:
        db_connection.rollback()
        print(f"Error updating database: {e}")
        raise
    finally:
        db_cursor.close()     
        db_connection.close()

def main():
    add_mr_link_to_db(393967, 'https://new-insurance-system.s3.us-east-1.amazonaws.com/uploads/record_19919052.pdf')

if __name__ == "__main__":
    main()