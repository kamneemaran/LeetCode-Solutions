class TweetCounts:

    def __init__(self):
        self.tweets = defaultdict(list)
        self.frequency = {
            "minute": 60,
            "hour": 3600,
            "day": 86400
        }

    def recordTweet(self, tweetName: str, time: int) -> None:
        self.tweets[tweetName].append(time)

    def getTweetCountsPerFrequency(self, freq: str, tweetName: str, startTime: int, endTime: int) -> list[int]:
        return self._calculate_bucket(self.frequency[freq], tweetName, startTime, endTime)
    def _calculate_bucket(self, freq: int, tweetName: str, startTime: int, endTime: int):
        bucketSize = (endTime - startTime) // freq + 1
        bucketCount = [0] * bucketSize
        timestamps = self.tweets[tweetName]

        for i in range(len(timestamps)):
            t = timestamps[i]
            if startTime <= t <= endTime:
                bucket_index = (t - startTime) // freq
                bucketCount[bucket_index] += 1
        return bucketCount

# Your TweetCounts object will be instantiated and called as such:
# obj = TweetCounts()
# obj.recordTweet(tweetName,time)
# param_2 = obj.getTweetCountsPerFrequency(freq,tweetName,startTime,endTime)