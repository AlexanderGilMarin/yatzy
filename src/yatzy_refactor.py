class Yatzy:

    @staticmethod
    def chance(*dice):
        return sum(dice)

    @staticmethod
    def yatzy(*dice):
        return 50 if len(set(dice)) == 1 else 0


    @staticmethod
    def sum_equals(value, *dice):
        return dice.count(value) * value

    @staticmethod
    def ones(*dice):
        return Yatzy.sum_equals(1, *dice)

    @staticmethod
    def twos(*dice):
        return Yatzy.sum_equals(2, *dice)

    @staticmethod
    def threes(*dice):
        return Yatzy.sum_equals(3, *dice)

    @staticmethod
    def fours(*dice):
        return Yatzy.sum_equals(4, *dice)

    @staticmethod
    def fives(*dice):
        return Yatzy.sum_equals(5, *dice)

    @staticmethod
    def sixes(*dice):
        return Yatzy.sum_equals(6, *dice)


    @staticmethod
    def max_repeated(times, *dice):
        for value in range(6, 0, -1):
            if dice.count(value) >= times:
                return value * times
        return 0

    @staticmethod
    def pair(*dice):
        return Yatzy.max_repeated(2, *dice)

    @staticmethod
    def three_of_a_kind(*dice):
        return Yatzy.max_repeated(3, *dice)

    @staticmethod
    def four_of_a_kind(*dice):
        return Yatzy.max_repeated(4, *dice)
    
    @staticmethod
    def two_pairs(*dice):
        pairs = []

        for value in range(6, 0, -1):
            if dice.count(value) >= 2:
                pairs.append(value)

        if len(pairs) == 2:
            return (pairs[0] + pairs[1]) * 2

        return 0
