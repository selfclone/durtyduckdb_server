from enum import Enum

class CommandTypeEnum(Enum):
    CLOSE = 0
    QUERY = 1
    FETCH = 2
    FETCHALL = 3
    DESCRIBE = 4
    NONQUERY = 5
    CONNECT = 6

    @classmethod
    def value_of(cls, value):
        for k, v in cls.__members__.items():
            if k == value:
                return v
        else:
            raise ValueError(f"'{cls.__name__}' enum not found for '{value}'")