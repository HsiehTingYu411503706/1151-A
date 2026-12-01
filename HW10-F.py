class Fighter:

    def __init__(self, name, hp, atk):
        self.name = name
        self.hp = int(hp)
        self.atk = int(atk)

    def attack(self, target):
        target.hp -= self.atk
        print(f"{self.name} attacks {target.name} for {self.atk} damage.")


def main():
    a_parts = input().split()
    b_parts = input().split()

    fighter_a = Fighter(a_parts[0], int(a_parts[1]), int(a_parts[2]))
    fighter_b = Fighter(b_parts[0], int(b_parts[1]), int(b_parts[2]))

    while fighter_a.hp > 0 and fighter_b.hp > 0:
        fighter_a.attack(fighter_b)
        if fighter_b.hp <= 0:
            break

        fighter_b.attack(fighter_a)
        if fighter_a.hp <= 0:
            break

    winner = fighter_a if fighter_a.hp > 0 else fighter_b
    print(f"{winner.name} wins!")


if __name__ == "__main__":
    main()
