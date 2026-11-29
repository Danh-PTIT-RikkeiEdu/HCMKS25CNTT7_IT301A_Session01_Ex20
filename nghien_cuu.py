import random
from bao_cao_ngay import daily_report


def main():
    rng = random.Random(42)
    orders = [
        {"code": f"DH{i}", "buyer": f"k{rng.randint(1, 750)}", "amount": rng.randint(1, 200) * 1000}
        for i in range(3000)
    ]
    daily_report(orders)


if __name__ == "__main__":
    main()
