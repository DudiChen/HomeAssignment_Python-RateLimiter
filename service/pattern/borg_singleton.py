

class Borg:
    hits_db = {}

    def __init__(self):
        self.__dict__ = self.hits_db

