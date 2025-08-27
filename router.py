from query import Query
from worker import DuckDbWorker
import uuid

class Router:

    def __init__(self):
        self._workers = dict()

    def route(self, query : str):
        q = Query(query)

        if q.CommandType.name == 'CONNECT':
            result = "True"
            error = ""

            cid = uuid.uuid4()
            
            try :
                q.CID = cid
                self._workers[str(cid)] = DuckDbWorker(q)
            
            except BaseException as re:
                error = re.args[0]
                result = "False"

            
            #{CID/command_enum/CMID/error/result}
            res = self._makeResponce(str(cid), q.CommandType.name, error, q.CMID, str(result))
            return res

        if q.CID in self._workers:
            (res, error) = self._workers[q.CID].makeWork(q)
            r = self._makeResponce(q.CID, q.CommandType.name, error, q.CMID, str(res))
            #{CID/command_enum/CMID/error/result}
            return r
        
    def _makeResponce(self, cid : str, command : str, error : str, CMID : str, res : str):
        #{CID/command_enum/CMID/error/result}
        return "{"+cid+"/"+command + "/"+CMID+"/" + error + "/" + res +"}"