class Solution:
    def candy(self, ratings: list[int]) -> int:
        candies=[1]*len(ratings)
        for i in range(len(ratings)):
            if i>0 and ratings[i]>ratings[i-1]:
                candies[i]=candies[i-1]+1
        for j in range(len(ratings)-1,-1,-1):
            if j<len(ratings)-1 and ratings[j]>ratings[j+1]:
                candies[j]=max(candies[j],candies[j+1]+1)
        return sum(candies)