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
