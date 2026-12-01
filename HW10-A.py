class Rectangle:

    def __init__(self, width, height):
        self.width = width
        self.height = height

    def get_area(self):
        return self.width * self.height

    def get_perimeter(self):
        return 2 * (self.width + self.height)


def main():
    n = int(input().strip())
    for _ in range(n):
        w, h = map(int, input().split())
        rect = Rectangle(w, h)
        print(f"Area: {rect.get_area()}, Perimeter: {rect.get_perimeter()}")


if __name__ == "__main__":
    main()
