import math


class Point:

    def __init__(self, x, y):
        self.x = x
        self.y = y

    def distance_to(self, other_point):
        dx = self.x - other_point.x
        dy = self.y - other_point.y
        return math.sqrt(dx**2 + dy**2)


def main():
    x1, y1 = map(int, input().split())
    x2, y2 = map(int, input().split())

    point_a = Point(x1, y1)
    point_b = Point(x2, y2)

    dist = point_a.distance_to(point_b)
    print(f"{dist:.4f}")


if __name__ == "__main__":
    main()
