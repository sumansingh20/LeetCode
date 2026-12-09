class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        n = len(s)
        m = len(sub)
        pos = {}
        for i, ch in enumerate(s):
            pos[ch] = pos.get(ch, 0) | (1 << i)
        mp = {}
        for old, new in mappings:
            if old not in mp:
                mp[old] = []
            mp[old].append(new)
        cand = {}
        for ch in set(sub):
            mask = pos.get(ch, 0)
            for nxt in mp.get(ch, []):
                mask |= pos.get(nxt, 0)
            cand[ch] = mask
        ans = (1 << (n - m + 1)) - 1
        for j, ch in enumerate(sub):
            ans &= cand[ch] >> j
            if ans == 0:
                return False
        return True