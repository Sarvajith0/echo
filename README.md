

**Start docker db:**

docker-compose up -d

**List the genres in the built songs list:**

docker compose exec db psql -U echo -d echo -c "SELECT genre, count(*) FROM tracks GROUP BY genre;"

**List no. of tracks:**

docker compose exec db psql -U echo -d echo -c "SELECT count(*) FROM tracks;"





Average genre precision@10:

w2: : 0.5285714285714286
