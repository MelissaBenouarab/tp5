# main.py
from SandwichDirector import SandwichDirector
from ConcreteBuilders import ShawarmaBuilder, GroundMeatBuilder, FriedWithOmeletBuilder

def main():
    director = SandwichDirector()

    # 1. Shawarma
    shawarma = ShawarmaBuilder()
    director.construct(shawarma)
    director.shawarma_sandwich()
    shawarma.sandwich.show()

    # 2. Ground meat
    ground = GroundMeatBuilder()
    director.construct(ground)
    director.ground_meat_sandwich()
    ground.sandwich.show()

    # 3. Fried with omelet
    fried = FriedWithOmeletBuilder()
    director.construct(fried)
    director.fried_with_omelet_sandwich()
    fried.sandwich.show()

if __name__ == "__main__":
    main()
