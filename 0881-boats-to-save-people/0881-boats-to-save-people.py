class Solution:
    def numRescueBoats(self, people: list[int], limit: int) -> int:
        people.sort(reverse=True)
        lightest = len(people)-1
        heaviest = 0
        boats = 0
        while heaviest <= lightest:


            if people[heaviest] + people[lightest] <= limit :# or (lightest == heaviest):
                lightest -= 1
            
            heaviest += 1
            boats += 1

        return boats

