import heapq
from collections import defaultdict

class Twitter:

    def __init__(self):
        self.tweets = defaultdict(list)       # userid, (counter, tweetid)
        self.followings = {}    # userid, set()
        self.counter = 0
        self.k = 10

    def postTweet(self, userId: int, tweetId: int) -> None:        
        self.tweets[userId].append((self.counter,tweetId))
        self.counter +=1

    def getNewsFeed(self, userId: int) -> List[int]:
        """
        All the users following by the person
        Now get their tweets including self.
        Get only top k recent tweets - Recent will be on top
        """
        users = set(self.followings[userId]) if userId in self.followings else set()
        users.add(userId)

        tweets = []

        for user in users:
            if self.tweets.get(user):
                tweets += self.tweets.get(user)[-self.k:]
        
        recent = []
        for tweet in tweets:
            heapq.heappush(recent, tweet)
            if len(recent) > self.k:
                heapq.heappop(recent)

        result = []
        while recent:
            result.append(heapq.heappop(recent)[1])
        return result[::-1]
        

    def follow(self, followerId: int, followeeId: int) -> None:
        # userid, followerids
        if followerId not in self.followings:
            self.followings[followerId] = set()
        
        self.followings[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId in self.followings and followeeId in self.followings[followerId]:
            self.followings[followerId].remove(followeeId)
        
