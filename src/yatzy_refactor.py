from src.pips import Pips


class Yatzy:

    ZERO = 0
    FIFTY = 50

    def __init__(self, *dice):
        self.dice = list(dice)

    @staticmethod
    def chance(*dice):
        return sum(dice)

    @staticmethod
    def yatzy(dice):
        return Yatzy.FIFTY if len(set(dice)) == 1 else Yatzy.ZERO

    @staticmethod
    def sum_equals(value, *dice):
        return dice.count(value) * value

    @staticmethod
    def ones(*dice):
        return Yatzy.sum_equals(Pips.ONE.value, *dice)

    @staticmethod
    def twos(*dice):
        return Yatzy.sum_equals(Pips.TWO.value, *dice)

    @staticmethod
    def threes(*dice):
        return Yatzy.sum_equals(Pips.THREE.value, *dice)


    def fours(self):
        return self.dice.count(Pips.FOUR.value) * Pips.FOUR.value

    def fives(self):
        return self.dice.count(Pips.FIVE.value) * Pips.FIVE.value

    def sixes(self):
        return self.dice.count(Pips.SIX.value) * Pips.SIX.value

    @staticmethod
    def max_repeated(times, *dice):
        for pip in Pips.reversedValues():
            if dice.count(pip) >= times:
                return pip * times
        return Yatzy.ZERO

    def score_pair(self, d1, d2, d3, d4, d5):
        return Yatzy.max_repeated(2, d1, d2, d3, d4, d5)

    def two_pair(self, d1, d2, d3, d4, d5):
        pairs = []
        dice = [d1, d2, d3, d4, d5]

        for value in range(6, 0, -1):
            if dice.count(value) >= 2:
                pairs.append(value)

        if len(pairs) == 2:
            return (pairs[0] + pairs[1]) * 2
        return Yatzy.ZERO

    @staticmethod
    def three_of_a_kind(d1, d2, d3, d4, d5):
        return Yatzy.max_repeated(3, d1, d2, d3, d4, d5)

    @staticmethod
    def four_of_a_kind(d1, d2, d3, d4, d5):
        return Yatzy.max_repeated(4, d1, d2, d3, d4, d5)

    @staticmethod
    def smallStraight(d1, d2, d3, d4, d5):
        dice = {d1, d2, d3, d4, d5}
        return 15 if not (set(Pips.values()) - {Pips.SIX.value} - dice) else Yatzy.ZERO


    @staticmethod
    def largeStraight(d1, d2, d3, d4, d5):
        dice = {d1, d2, d3, d4, d5}
        return 20 if not (Pips.minus(Pips.ONE) - dice) else Yatzy.ZERO
    

    @staticmethod
    def fullHouse(d1, d2, d3, d4, d5):
        dice = [d1, d2, d3, d4, d5]
        pair = Yatzy.max_repeated(2, *dice)
        three = Yatzy.max_repeated(3, *dice)

        if pair and three:
            return pair + three
        return Yatzy.ZERO
