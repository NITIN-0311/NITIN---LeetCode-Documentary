class Solution:
    def numRescueBoats(self, people: list[int], limit: int) -> int:
        carried = set()
        people.sort(reverse=True)
        lightest = len(people)-1
        heaviest = 0
        boats = 0
        while heaviest <= lightest:
            carried.add(heaviest)
            if people[heaviest] + people[lightest] <= limit :# or (lightest == heaviest):
                carried.add(lightest)
                lightest -= 1

            heaviest += 1
            boats += 1

        return boats

