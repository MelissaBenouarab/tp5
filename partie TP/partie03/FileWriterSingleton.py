class FileWriterSingleton(object):
    _instance = None
    _file = None

    def __new__(cls, filename):
        if cls._instance is None:
            cls._instance = object.__new__(cls)
            cls._instance._file = open(filename, "w")
        return cls._instance

    def write(self, text):
        self._file.write(text)

    def close(self):
        self._file.close()

fw1 = FileWriterSingleton("log.txt")
fw2 = FileWriterSingleton("log.txt")

fw1.write("Bonjour\n")
fw2.write("C'est la partie 3 du tp MTI\n")

assert fw1 is fw2
fw1.close()
