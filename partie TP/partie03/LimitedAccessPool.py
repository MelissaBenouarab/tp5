class LimitedInstance(object):
    _instances = []
    _MAX = 3

    def __new__(cls):
        if len(cls._instances) < cls._MAX:
            instance = object.__new__(cls)
            cls._instances.append(instance)
            return instance
        else:
            print("Limite atteinte : renvoi d'une instance existante")
            return cls._instances[0]

a = LimitedInstance()
b = LimitedInstance()
c = LimitedInstance()
d = LimitedInstance()   # Renvoie la 1ère instance

print(a, b, c, d)       # d == a
