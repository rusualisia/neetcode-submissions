class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq=defaultdict(int)
        for n in nums:
            freq[n]+=1
        sortat= sorted(freq.keys(), key=lambda x: freq[x], reverse=True)
        rez=[]
        for i in range(k):
            rez.append(sortat[i])
        return rez