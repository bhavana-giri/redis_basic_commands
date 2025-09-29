# Redis Rate Limiter Implementation

This project demonstrates two different approaches to implementing rate limiting using Redis data structures. The implementation shows how to use Redis Sorted Sets and Redis Streams to build efficient rate limiters.

## Prerequisites

1. **Redis Server**: You need a running Redis server
   - **macOS**: `brew install redis && redis-server`
   - **Ubuntu**: `sudo apt-get install redis-server && redis-server`
   - **Docker**: `docker run -d -p 6379:6379 redis:latest`

2. **Python 3.7+**: Make sure you have Python installed

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Start Redis server (if not already running):
   ```bash
   redis-server
   ```

## Usage

Run the rate limiter demo:
```bash
python redis_basic_commands.py
```

## What the Script Demonstrates

The script implements and compares two rate limiting algorithms:

### 🔢 Rate Limiter using Sorted Sets
- Uses Redis `ZADD` to track request timestamps
- `ZREMRANGEBYSCORE` to remove expired entries
- `ZCARD` to count current requests in the time window
- **Configuration**: 10 requests per 60-second window

**How it works:**
1. Remove all entries older than the current time window
2. Check the current count of requests
3. If under the limit, add the new timestamp
4. Return whether the request is allowed

### 📊 Rate Limiter using Streams
- Uses Redis `XADD` to track request timestamps
- `XTRIM` with `MINID` to remove expired entries
- `XLEN` to count current requests in the time window
- **Configuration**: 10 requests per 60-second window

**How it works:**
1. Trim stream entries older than the time window
2. Check the current length of the stream
3. If under the limit, add the new request entry
4. Return whether the request is allowed

## Test Data

The script tests both implementations with the same sequence of timestamps:
```
[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 13, 61, 75, 88, 100, 129, 185]
```

This data is designed to test:
- **Burst requests**: Multiple requests in quick succession (1-10)
- **Window expiration**: Requests after the 60-second window (61, 75, etc.)
- **Rate limit enforcement**: What happens when the limit is exceeded

## Output

The script provides detailed output showing:
- Incoming request timestamps
- Current count of requests in the window
- Whether each request is allowed or rate-limited
- Comparison between the two approaches

## Key Differences

| Feature | Sorted Sets | Streams |
|---------|-------------|---------|
| **Memory Usage** | Lower (stores only timestamps) | Higher (stores full entries) |
| **Cleanup** | Manual (`ZREMRANGEBYSCORE`) | Automatic (`XTRIM`) |
| **Precision** | Exact timestamp matching | ID-based precision |
| **Performance** | Faster for simple counting | Better for complex scenarios |

## Cleanup

The script automatically cleans up all test data using `DELETE` commands, so it won't leave test data in your Redis instance.

