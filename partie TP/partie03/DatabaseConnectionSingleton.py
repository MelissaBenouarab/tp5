class DatabaseConnectionSingleton(object):
    _instance = None
    _connected = False

    def __new__(cls):
        if cls._instance is None:
            cls._instance = object.__new__(cls)
            cls._connected = False
        return cls._instance

    def connect(self):
        if not self._connected:
            print("Connexion à la base ouverte")
            self._connected = True
        else:
            print("Connexion déjà existante")

    def close(self):
        if self._connected:
            print("Connexion fermée")
            self._connected = False


db1 = DatabaseConnectionSingleton()
db2 = DatabaseConnectionSingleton()

db1.connect()
db2.connect()

assert db1 is db2

db1.close()
