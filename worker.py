from query import Query
import duckdb
import localConfig

class DuckDbWorker:
    def __init__(self, q : Query):
        self._queries = dict()
        self._q = self._connect(q.Query)
    
    def _connect(self, dbName : str):        
        return duckdb.connect(localConfig.PATH_TO_DB_FOLDER + dbName + ".duckdb")

    def makeWork(self, q: Query):
        result = ""
        error = ""

        match q.CommandType.name:
            case 'DESCRIBE' | 'NONQUERY':
                #execute query return result
                result = self._q.sql(q.Query)
            case 'FETCH':
                if q.CMID not in self._queries:
                    raise ValueError("no query for fetch")
                else:
                    result = self._queries[q.CMID].fetchone()
                    if result == None:
                        del self._queries[q.CMID]
                #check query and fetch one
            case 'FETCHALL':
                #check query and fetch all
                if q.CMID not in self._queries:
                    error = "no query for fetch"
                else:
                    result = self._queries[q.CMID].fetchall()
                    del self._queries[q.CMID]
            case 'QUERY':
                #check CMID not in dict and make query
                if q.CMID not in self._queries:
                    res = self._q.sql(q.Query)
                    self._queries[q.CMID] = res
                    result = "True"
            case 'CLOSE':
                close = 1
                result = "True"

        return (result, error)