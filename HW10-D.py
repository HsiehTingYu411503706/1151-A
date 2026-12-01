class Student:

    def __init__(self, name):
        self.name = name
        self.scores = []

    def add_score(self, score):
        self.scores.append(score)

    def calculate_average(self):
        if not self.scores:
            return 0.0
        return sum(self.scores) / len(self.scores)


def main():
    name = input().strip()
    student = Student(name)

    n = int(input().strip())
    for _ in range(n):
        parts = input().split()
        command = parts[0]

        if command == "add":
            score = float(parts[1])
            student.add_score(score)
        elif command == "avg":
            print(f"{student.calculate_average():.2f}")


if __name__ == "__main__":
    main()
