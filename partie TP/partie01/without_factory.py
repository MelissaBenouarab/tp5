#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys

# Base class
class Shape:
    def draw(self):
        raise NotImplementedError

    def erase(self):
        raise NotImplementedError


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


class Triangle(Shape):
    def draw(self):
        print("Triangle.draw")

    def erase(self):
        print("Triangle.erase")


class Rectangle(Shape):
    def draw(self):
        print("Rectangle.draw")

    def erase(self):
        print("Rectangle.erase")


if __name__ == "__main__":
    for shape_type in ("Circle", "Square", "Triangle", "Rectangle", "Circle"):
        if shape_type == "Circle":
            shape = Circle()
        elif shape_type == "Square":
            shape = Square()
        elif shape_type == "Triangle":
            shape = Triangle()
        elif shape_type == "Rectangle":
            shape = Rectangle()
        else:
            print("Bad shape creation:", shape_type)
            sys.exit()

        shape.draw()
        shape.erase()
