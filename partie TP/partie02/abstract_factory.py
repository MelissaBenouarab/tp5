# ----- Classes de base -----

class Shape:
    def draw(self):
        pass

    def erase(self):
        pass


class Circle(Shape):
    def draw(self):
        print("Circle.draw")

    def erase(self):
        print("Circle.erase")


class Square(Shape):
    def draw(self):
        print("Square.draw")

    def erase(self):
        print("Square.erase")


# ----- Sous-classes 2D -----

class Circle2D(Circle):
    def draw(self):
        print("Circle.draw2D")

    def erase(self):
        print("Circle.erase2D")


class Square2D(Square):
    def draw(self):
        print("Square.draw2D")

    def erase(self):
        print("Square.erase2D")


# ----- Sous-classes 3D -----

class Circle3D(Circle):
    def draw(self):
        print("Circle.draw3D")

    def erase(self):
        print("Circle.erase3D")


class Square3D(Square):
    def draw(self):
        print("Square.draw3D")

    def erase(self):
        print("Square.erase3D")


# ----- Abstract Factory -----

class ShapeFactory:
    @staticmethod
    def createShape(type):
        pass


# ----- Factory 2D -----

class ShapeFactory2D(ShapeFactory):
    @staticmethod
    def createShape(type):
        if type == "Circle":
            return Circle2D()
        elif type == "Square":
            return Square2D()
        else:
            return None


# ----- Factory 3D -----

class ShapeFactory3D(ShapeFactory):
    @staticmethod
    def createShape(type):
        if type == "Circle":
            return Circle3D()
        elif type == "Square":
            return Square3D()
        else:
            return None


# ===== EXEMPLE CREATION 2D =====

print("=== Shapes 2D ===")
for t in ("Circle", "Square", "Circle", "Square"):
    shape = ShapeFactory2D.createShape(t)
    shape.draw()
    shape.erase()


# ===== EXEMPLE CREATION 3D =====

print("\n=== Shapes 3D ===")
for t in ("Circle", "Square", "Circle", "Square"):
    shape = ShapeFactory3D.createShape(t)
    shape.draw()
    shape.erase()
