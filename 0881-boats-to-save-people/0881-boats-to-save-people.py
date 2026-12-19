class Solution:
    def numRescueBoats(self, people : list[int], limit: int) -> int:
        people.sort(reverse=True)

        heaviest, lightest = 0, len(people)-1 
        people_limit, boats = 2, 0
        
        while heaviest <= lightest:
            people_count, boatweight = 0, 0

            while (heaviest <= lightest) and (people_count < people_limit) and (boatweight + people[heaviest] <= limit) :
                boatweight += people[heaviest]
                people_count, heaviest = people_count + 1, heaviest + 1

            while (lightest >= heaviest) and (people_count < people_limit) and (boatweight + people[lightest] <= limit) :
                boatweight += people[lightest]
                people_count, lightest = people_count + 1, lightest - 1
                        
            boats += 1
            
        return boats           

