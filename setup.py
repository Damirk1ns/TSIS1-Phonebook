from connect import get_connection

def run_sql_file(filename):
    conn = get_connection()
    with open(filename, 'r', encoding='utf-8') as f:
        sql = f.read()
    try:
        with conn.cursor() as cur:
            cur.execute(sql)
        conn.commit()
        print(f" {filename} done.")
    except Exception as e:
        conn.rollback()
        print(f" {filename} error: {e}")
    finally:
        conn.close()

if __name__ == '__main__':
    run_sql_file('schema.sql')
    run_sql_file('procedures.sql')