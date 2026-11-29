import sqlite3

def summary(transactions, decisions):
    with sqlite3.connect(":memory:") as db:
        db.executescript('''
            CREATE TABLE transactions (id INTEGER PRIMARY KEY, channel TEXT NOT NULL);
            CREATE TABLE decisions (transaction_id INTEGER, confirmed INTEGER CHECK(confirmed IN (0, 1)));
        ''')
        db.executemany('INSERT INTO transactions VALUES (?, ?)', transactions)
        db.executemany('INSERT INTO decisions VALUES (?, ?)', decisions)
        return db.execute('''
            WITH resolved AS (
                SELECT transaction_id, MAX(confirmed) AS ever_confirmed
                FROM decisions GROUP BY transaction_id
            )
            SELECT t.channel, COUNT(*), SUM(COALESCE(r.ever_confirmed, 0))
            FROM transactions t LEFT JOIN resolved r ON t.id = r.transaction_id
            GROUP BY t.channel ORDER BY t.channel
        ''').fetchall()

if __name__ == '__main__':
    print(summary([(1, 'app'), (2, 'app'), (3, 'branch')], [(1, 1), (1, 1)]))
