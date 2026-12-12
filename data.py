import mysql.connector 


def creat_data():
    # ===================== making the data base ===================================

    con = mysql.connector.connect(

        host='localhost',
        user='root',
        password=''
    )
# ================== real making the database====================
    cur = con.cursor()
    cur.execute("CREATE DATABASE IF NOT EXISTS my_school")
# ===================== to make the table inside inside the database ===================
    cur.execute("USE my_school")

    cur.execute("""
        CREATE TABLE IF NOT EXISTS teachers (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(100),
            gender VARCHAR(100),
            contact VARCHAR(100),
            subject VARCHAR(100)

                    )
                """)

    cur.execute("""
            CREATE TABLE IF NOT EXISTS managers (
                id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(100),
                gender VARCHAR(100),
                contact VARCHAR(100),
                section VARCHAR(100)
    
                        )
                    """)


# ================ making changes and closing the data base=============================
    con.commit()
    con.close()


creat_data()
