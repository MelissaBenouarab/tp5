#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys

# --- Shapes ---
class Circle:
    def draw(self):
        print("Circle.draw")
    def erase(self):
        print("Circle.erase")

class Square:
    def draw(self):
        print("Square.draw")
    def erase(self):
        print("Square.erase")

class Triangle:
    def draw(self):
        print("Triangle.draw")
    def erase(self):
        print("Triangle.erase")

class Rectangle:
    def draw(self):
        print("Rectangle.draw")
    def erase(self):
        print("Rectangle.erase")

# --- Factory Method: specialized factories ---
class ShapeFactory_SCT:  # Squares, Circles, Triangles
    @staticmethod
    def createShape(type):
        if type == "Circle":
            return Circle()
        elif type == "Square":
            return Square()
        elif type == "Triangle":
            return Triangle()
        else:
            print("Bad shape creation: " + type)
            sys.exit(1)

class ShapeFactory_SCR:  # Squares, Circles, Rectangles
    @staticmethod
    def createShape(type):
        if type == "Circle":
            return Circle()
        elif type == "Square":
            return Square()
        elif type == "Rectangle":
            return Rectangle()
        else:
            print("Bad shape creation: " + type)
            sys.exit(1)

# --- Main program to test ---
if __name__ == "__main__":
    print("Testing ShapeFactory_SCT:")
    for t in ("Circle", "Square", "Triangle"):
        shape = ShapeFactory_SCT.createShape(t)
        shape.draw()
        shape.erase()

    print("\nTesting ShapeFactory_SCR:")
    for t in ("Circle", "Square", "Rectangle"):
        shape = ShapeFactory_SCR.createShape(t)
        shape.draw()
        shape.erase()
