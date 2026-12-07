class Solution(object):
    def minimumBuckets(self, hamsters):
        food = 0
        n = len(hamsters)
        i = 0

        while i < n:
            if hamsters[i] == 'H':
                # Bucket already placed on the left
                if i > 0 and hamsters[i-1] == 'B':
                    i += 1
                    continue

                # Place bucket on the right
                if i + 1 < n and hamsters[i+1] == '.':
                    food += 1
                    hamsters = hamsters[:i+1] + 'B' + hamsters[i+2:]
                    i += 2

                # Otherwise, place bucket on the left
                elif i > 0 and hamsters[i-1] == '.':
                    food += 1
                    hamsters = hamsters[:i-1] + 'B' + hamsters[i:]

                else:
                    return -1
            else:
                i += 1

        return food