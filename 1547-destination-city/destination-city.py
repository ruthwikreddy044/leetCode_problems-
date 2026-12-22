
class Solution:
    def destCity(self, paths: list[list[str]]) -> str:
        start = []

        for u, v in paths:
            if u not in start:
                start.append(u)
           

        for u, v in paths:
            if v not in start:
                return v
