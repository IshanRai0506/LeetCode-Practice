
class Solution:
    def friendRequests(self, n, restrictions, requests):

        parent = list(range(n))

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        result = []

        for u, v in requests:

            pu = find(u)
            pv = find(v)

            # Already in the same group
            if pu == pv:
                result.append(True)
                continue

            # Check all restrictions
            can_be_friends = True

            for x, y in restrictions:
                px = find(x)
                py = find(y)

                if (pu == px and pv == py) or \
                   (pu == py and pv == px):

                    can_be_friends = False
                    break

            if can_be_friends:
                parent[pu] = pv
                result.append(True)
            else:
                result.append(False)

        return result