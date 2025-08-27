import duckdb
from duckdb import DuckDBPyConnection

def create_words(fp : str):
    con = duckdb.connect(fp)
    con.sql("CREATE SEQUENCE seq_wordsid START 1;")
    con.sql("CREATE TABLE words (id INTEGER primary key default nextval('seq_wordsid'), word varchar(255), wtype integer, im blob)");
    con.table("words").show()
    con.close()

def get_nouns(fp : str):
    con = duckdb.connect(fp)
 #   con.sql("insert into words(word, wtype) values ('word1',1)")
 #   con.sql("insert into words(word, wtype) values ('word2',2)")
 #   con.sql("insert into words(word, wtype) values ('word3',3)")

    res = con.sql("SELECT id, word, wtype, im from words")
    rr = res.fetchall()
    ll = res.fetchone()
    ll2 = res.fetchone()
    ll2 = res.fetchone()
    ll2 = res.fetchone()
    ll2 = res.fetchone()
    ll2 = res.fetchone()
    ll2 = res.fetchone()
    ll2 = res.fetchone()
    ll2 = res.fetchone()
    ll2 = res.fetchone()
    return rr

#create_words("test.duckdb")
aa = get_nouns("test.duckdb")
print(aa)
#a = "[(1, 'word1', 1, None), (2, 'word2', 2, None), (3, 'word3', 3, None), (4, 'word1', 1, None), (5, 'word2', 2, None), (6, 'word3', 3, None)]"
#tt = eval(a)

#print(tt[1])

#[(1, 'word1', 1, None), (2, 'word2', 2, None), (3, 'word3', 3, None), (4, 'word1', 1, None), (5, 'word2', 2, None), (6, 'word3', 3, None)]