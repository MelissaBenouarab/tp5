#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys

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

class ShapeFactory:
    @staticmethod
    def createShape(type):
        if type == "Circle":
            return Circle()
        elif type == "Square":
            return Square()
        elif type == "Triangle":
            return Triangle()
        elif type == "Rectangle":
            return Rectangle()
        else:
            print("Bad shape creation: " + type)
            sys.exit(1)

if __name__ == "__main__":
    for type in ("Circle", "Square", "Triangle", "Rectangle"):
        shape = ShapeFactory.createShape(type)
        shape.draw()
        shape.erase()
