class Solution:
    def numRescueBoats(self, people: list[int], limit: int) -> int:
        people_limit = 2 
        people.sort(reverse=True)
        lightest = len(people)-1
        heaviest = 0
        boats = 0
        boarded = 0
        while boarded < len(people):
            print('boarded ',boarded)
            people_count = 0
            boatweight = 0

            while (heaviest <= lightest) and (people_count < people_limit) and (boatweight + people[heaviest] <= limit) :
                boarded += 1
                boatweight += people[heaviest]
                people_count += 1
                heaviest += 1
                print('heavy')

            while (lightest >= heaviest) and (people_count < people_limit) and (boatweight + people[lightest] <= limit) :
                boatweight += people[lightest]
                people_count += 1
                lightest -=1
                boarded += 1
                print('light')

            boats += 1

        return boats

