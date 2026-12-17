class Solution:
    def lemonadeChange(self, bills: list[int]) -> bool:
        cash = 0
        cost = 5

        five = ten = twenty = 0

        for bill in bills:
            to_give = bill - 5
            while to_give >= 20 and twenty: 
                print(f'deducting twenty from {to_give}')
                to_give -= 20
                print(f'remaining {to_give}')
                twenty -= 1
            while to_give >= 10 and ten:
                print(f'deducting ten from {to_give}')
                to_give -= 10
                print(f'remaining {to_give}')
                ten -= 1
            while to_give >= 5 and five:
                print(f'deducting five from {to_give}')
                to_give -= 5
                print(f'remaining {to_give}')
                five -= 1
            
            if to_give:
                print(f'for {bill} we cant fullfill because {to_give} is stil there and no coins left')
                return False
            
            if bill == 5:
                five += 1
            elif bill == 10:
                ten += 1
            elif bill == 20:
                twenty += 1
            
        
        return True

            