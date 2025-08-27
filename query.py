from commandType import CommandTypeEnum
import uuid

class Query:
    def __init__(self, q : str):
        self._parse(q)

    def _parse(self, q : str):
        #connect:dbName
        #{CID/command_enum/CMID/query}

        sp = q.replace("{","").replace("}","").split('/', maxsplit=3)
        if len(sp) == 4:
            self.CID = sp[0]
            self.CommandType = CommandTypeEnum.value_of(sp[1])
            self.CMID = sp[2]
            self.Query = sp[3]