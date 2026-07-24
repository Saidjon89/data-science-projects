import pandas as pd
import sqlite3
import matplotlib.pyplot as plt

def tahlil(shahar=None, min_ball=0):
    conn = sqlite3.connect("talabalar.db")
    
    # SQL so'rovni avtomatik yasash
    query = f"SELECT * FROM talabalar WHERE ball >= {min_ball}"
    if shahar:
        query += f" AND shahar = '{shahar}'"
    
    df = pd.read_sql(query, conn)
    
    print(f"\n--- Natija ---")
    print(df)
    print(f"O'rtacha ball: {df['ball'].mean()}")
    print(f"Eng yaxshi: {df.loc[df['ball'].idxmax(), 'ism']}")
    
    df.plot(kind="bar", x="ism", y="ball", title="Talabalar ballari")
    plt.show()
    
    conn.close()

# Ishlatish
tahlil()                          # Hammasi
tahlil(shahar="Toshkent")        # Faqat Toshkent
tahlil(min_ball=90)              # Faqat 90+ ball