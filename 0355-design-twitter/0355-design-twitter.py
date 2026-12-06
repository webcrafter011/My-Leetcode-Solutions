class Twitter:

    def __init__(self):
        self.cnt = 0
        self.followee = defaultdict(set) # user -> users followed by that user
        self.tweets = defaultdict(list) # user -> [count of the tweet, tweetId]
        

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets[userId].append([self.cnt, tweetId])
        self.cnt -= 1

    def getNewsFeed(self, userId: int) -> list[int]:
        heap = self.tweets[userId][::]
        res = []

        for followeeId in self.followee[userId]:
            heap.extend(self.tweets[followeeId])
        
        heapq.heapify(heap)

        while heap and len(res) < 10:
            index, tweetId = heapq.heappop(heap)
            res.append(tweetId)
        
        return res
        

    def follow(self, followerId: int, followeeId: int) -> None:
        # follower means the person who is following 
        # followee means the person who is being followed by the follower 
        self.followee[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        # follower means the person who is following 
        # followee means the person who is being followed by the follower 
        self.followee[followerId].discard(followeeId)


