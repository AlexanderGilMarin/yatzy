class Yatzy:

    @staticmethod
    def chance(d1, d2, d3, d4, d5):
        total = 0
        total += d1
        total += d2
        total += d3
        total += d4
        total += d5
        return total

    @staticmethod
    def yatzy(dice):
        counts = [0] * (len(dice) + 1)
        for die in dice:
            counts[die - 1] += 1
        for i in range(len(counts)):
            if counts[i] == 5:
                return 50
        return 0

    @staticmethod
    def ones(d1, d2, d3, d4, d5):
        total = 0
        if d1 == 1:
            total += 1
        if d2 == 1:
            total += 1
        if d3 == 1:
            total += 1
        if d4 == 1:
            total += 1
        if d5 == 1:
            total += 1
        return total

    @staticmethod
    def twos(d1, d2, d3, d4, d5):
        total = 0
        if d1 == 2:
            total += 2
        if d2 == 2:
            total += 2
        if d3 == 2:
            total += 2
        if d4 == 2:
            total += 2
        if d5 == 2:
            total += 2
        return total

    @staticmethod
    def threes(d1, d2, d3, d4, d5):
        total = 0
        if d1 == 3:
            total += 3
        if d2 == 3:
            total += 3
        if d3 == 3:
            total += 3
        if d4 == 3:
            total += 3
        if d5 == 3:
            total += 3
        return total

    def __init__(self, d1=0, d2=0, d3=0, d4=0, d5=0):
        self.dice = [0] * 5
        self.dice[0] = d1
        self.dice[1] = d2
        self.dice[2] = d3
        self.dice[3] = d4
        self.dice[4] = d5

    def fours(self):
        total = 0
        for i in range(5):
            if self.dice[i] == 4:
                total += 4
        return total

    def fives(self):
        total = 0
        for i in range(len(self.dice)):
            if self.dice[i] == 5:
                total += 5
        return total

    def sixes(self):
        total = 0
        for i in range(len(self.dice)):
            if self.dice[i] == 6:
                total += 6
        return total

    def score_pair(self, d1, d2, d3, d4, d5):
        counts = [0] * 6
        counts[d1 - 1] += 1
        counts[d2 - 1] += 1
        counts[d3 - 1] += 1
        counts[d4 - 1] += 1
        counts[d5 - 1] += 1

        for i in range(6):
            if counts[6 - i - 1] == 2:
                return (6 - i) * 2
        return 0

    @staticmethod
    def two_pair(d1, d2, d3, d4, d5):
        counts = [0] * 6
        counts[d1 - 1] += 1
        counts[d2 - 1] += 1
        counts[d3 - 1] += 1
        counts[d4 - 1] += 1
        counts[d5 - 1] += 1

        pairs = 0
        score = 0
        for i in range(6):
            if counts[6 - i - 1] >= 2:
                pairs += 1
                score += (6 - i)

        if pairs == 2:
            return score * 2
        return 0

    @staticmethod
    def four_of_a_kind(d1, d2, d3, d4, d5):
        counts = [0] * 6
        counts[d1 - 1] += 1
        counts[d2 - 1] += 1
        counts[d3 - 1] += 1
        counts[d4 - 1] += 1
        counts[d5 - 1] += 1

        for i in range(6):
            if counts[i] >= 4:
                return (i + 1) * 4
        return 0

    @staticmethod
    def three_of_a_kind(d1, d2, d3, d4, d5):
        counts = [0] * 6
        counts[d1 - 1] += 1
        counts[d2 - 1] += 1
        counts[d3 - 1] += 1
        counts[d4 - 1] += 1
        counts[d5 - 1] += 1

        for i in range(6):
            if counts[i] >= 3:
                return (i + 1) * 3
        return 0

    @staticmethod
    def smallStraight(d1, d2, d3, d4, d5):
        counts = [0] * 6
        counts[d1 - 1] += 1
        counts[d2 - 1] += 1
        counts[d3 - 1] += 1
        counts[d4 - 1] += 1
        counts[d5 - 1] += 1

        if (counts[0] == 1 and counts[1] == 1 and counts[2] == 1 and
                counts[3] == 1 and counts[4] == 1):
            return 15
        return 0

    @staticmethod
    def largeStraight(d1, d2, d3, d4, d5):
        counts = [0] * 6
        counts[d1 - 1] += 1
        counts[d2 - 1] += 1
        counts[d3 - 1] += 1
        counts[d4 - 1] += 1
        counts[d5 - 1] += 1

        if (counts[1] == 1 and counts[2] == 1 and counts[3] == 1 and
                counts[4] == 1 and counts[5] == 1):
            return 20
        return 0

    @staticmethod
    def fullHouse(d1, d2, d3, d4, d5):
        counts = [0] * 6
        counts[d1 - 1] += 1
        counts[d2 - 1] += 1
        counts[d3 - 1] += 1
        counts[d4 - 1] += 1
        counts[d5 - 1] += 1

        has_pair = False
        pair_value = 0
        has_three = False
        three_value = 0

        for i in range(6):
            if counts[i] == 2:
                has_pair = True
                pair_value = i + 1

        for i in range(6):
            if counts[i] == 3:
                has_three = True
                three_value = i + 1

        if has_pair and has_three:
            return pair_value * 2 + three_value * 3
        return 0
