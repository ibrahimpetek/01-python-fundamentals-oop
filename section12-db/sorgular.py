import psycopg

with psycopg.connect(
    host="localhost",
    port=5432,
    dbname="ogrenme_db",
    user="postgres",
    password="SIFRE",
) as conn:
    with conn.cursor() as cur:
        # 1. Tablo oluştur
        cur.execute("""
            CREATE TABLE IF NOT EXISTS urunler (
                id SERIAL PRIMARY KEY,
                urun_adi VARCHAR(100) NOT NULL,
                fiyat NUMERIC(10, 2) NOT NULL,
                stok INTEGER DEFAULT 0
            );
        """)

        # 2. Ekle (RETURNING id ile eklenen id'yi al)
        cur.execute(
            "INSERT INTO urunler (urun_adi, fiyat, stok) VALUES (%s, %s, %s) RETURNING id;",
            ("Samsung S20", 10000.00, 15),
        )
        yeni_id = cur.fetchone()[0]

        # 3. Oku (fetchone -> tek tuple / None, fetchall -> liste)
        cur.execute("SELECT id, urun_adi, fiyat, stok FROM urunler WHERE id = %s;", (yeni_id,))
        print(cur.fetchone())

        # 4. Güncelle (WHERE unutma; cur.rowcount etkilenen satırı verir)
        cur.execute(
            "UPDATE urunler SET fiyat = %s WHERE id = %s;",
            (11000.00, yeni_id),
        )

        # 5. Sil (WHERE unutma)
        cur.execute("DELETE FROM urunler WHERE id = %s;", (yeni_id,))