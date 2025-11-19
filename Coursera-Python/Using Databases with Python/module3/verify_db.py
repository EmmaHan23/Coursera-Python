import sqlite3

conn = sqlite3.connect('trackdb.sqlite')
cur = conn.cursor()

# Check table structure
print("=== Database Structure ===")
cur.execute("SELECT name FROM sqlite_master WHERE type='table'")
tables = [row[0] for row in cur.fetchall()]
print("Tables:", tables)

for table in ['Artist', 'Genre', 'Album', 'Track']:
    print(f"\n{table} table structure:")
    cur.execute(f"PRAGMA table_info({table})")
    for row in cur.fetchall():
        print(f"  {row[1]} ({row[2]})")

# Check data counts
print("\n=== Data Counts ===")
cur.execute("SELECT COUNT(*) FROM Artist")
print(f"Artists: {cur.fetchone()[0]}")
cur.execute("SELECT COUNT(*) FROM Genre")
print(f"Genres: {cur.fetchone()[0]}")
cur.execute("SELECT COUNT(*) FROM Album")
print(f"Albums: {cur.fetchone()[0]}")
cur.execute("SELECT COUNT(*) FROM Track")
print(f"Tracks: {cur.fetchone()[0]}")

# Test the grading query
print("\n=== Test Query (as specified) ===")
cur.execute('''SELECT Track.title, Artist.name, Album.title, Genre.name 
    FROM Track JOIN Genre JOIN Album JOIN Artist 
    ON Track.genre_id = Genre.id AND Track.album_id = Album.id 
        AND Album.artist_id = Artist.id
    ORDER BY Artist.name LIMIT 3''')

for row in cur:
    print(f"{row[0]} | {row[1]} | {row[2]} | {row[3]}")

# Test with explicit Track.title ordering
print("\n=== Test Query (with Track.title ordering) ===")
cur.execute('''SELECT Track.title, Artist.name, Album.title, Genre.name 
    FROM Track JOIN Genre JOIN Album JOIN Artist 
    ON Track.genre_id = Genre.id AND Track.album_id = Album.id 
        AND Album.artist_id = Artist.id
    ORDER BY Artist.name, Track.title LIMIT 3''')

for row in cur:
    print(f"{row[0]} | {row[1]} | {row[2]} | {row[3]}")

cur.close()
conn.close()

