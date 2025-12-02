from CarDirector import CarDirector
from BasicCarBuilder import BasicCarBuilder
from FullOptionCarBuilder import FullOptionCarBuilder
from CustomCarBuilder import CustomCarBuilder

def main():
    director = CarDirector()

    print("\n=== Basic Car ===")
    builder1 = BasicCarBuilder()
    director.construct(builder1)
    director.build_basic_car()
    builder1.car.show()

    print("\n=== Full Option Car ===")
    builder2 = FullOptionCarBuilder()
    director.construct(builder2)
    director.build_full_option()
    builder2.car.show()

    print("\n=== Custom Car ===")
    builder3 = CustomCarBuilder()
    director.construct(builder3)
    director.build_custom_car(gps=True, sunroof=True)
    builder3.car.show()

if __name__ == "__main__":
    main()
