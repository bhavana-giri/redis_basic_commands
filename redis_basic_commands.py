import redis

key = "rate_limiter"
limit = 10
period = 60

def rate_limiter_stream(r: redis.Redis, timestamp: int):
    print(f"Incoming request Timestamp: {timestamp}")
    # remove entries older than the time window (period)
    left = max(0, timestamp - period)          
    min_id = f"{left}-0"
    r.xtrim(key, minid=min_id)
    # Check if we're within the limit
    current_count = r.xlen(key)
    print(f"Current count: {current_count}")
    if current_count <limit:
        r.xadd(key, {"t" : timestamp}, id=f"{timestamp}-0")
        return True
    else:
        return False



def rate_limiter_sorted_set(r: redis.Redis, timestamp: int):
    print(f"Incoming request Timestamp: {timestamp}")
    # Remove entries older than the time window (period)
    r.zremrangebyscore(key, 0, timestamp - period)
    # Check if we're within the limit
    current_count = r.zcard(key)
    print(f"Current count: {current_count}")
    # if incoming request is within the limit, add the timestamp to the set
    if current_count < limit:
        r.zadd(key, {timestamp: timestamp})
        return True
    else:
        return False

def main():
    r = redis.Redis(host='localhost', port=6379, db=0, decode_responses=True)
    r.delete(key)
    request_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 13, 61, 75, 88, 100, 129, 185]
    print("--------------------------------")
    print("Rate limiter using sorted set")
    print("--------------------------------")
    for timestamp in request_list:
        if rate_limiter_sorted_set(r, timestamp):
            print("Limit not exceeded")
        else:
            print("Limit exceeded")

    r.delete(key)
    print("--------------------------------")
    print("Rate limiter using stream")
    print("--------------------------------")
    r.delete(key)
    for timestamp in request_list:
        if rate_limiter_stream(r, timestamp):
            print("Limit not exceeded")
        else:
            print("Limit exceeded")

if __name__ == "__main__":
    main()