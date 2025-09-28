# Redis Basic Commands Demo

This project demonstrates basic Redis operations using the `redis-py` library in Python.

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

Run the demo script:
```bash
python redis_basic_commands.py
```

## What the Script Demonstrates

The script covers these Redis operations:

### 🔤 String Operations
- `SET`, `GET` - Basic key-value storage
- `MSET`, `MGET` - Multiple key operations
- `INCR`, `DECR` - Numeric operations
- `APPEND` - String concatenation

### 📝 List Operations
- `LPUSH`, `RPUSH` - Add elements to list
- `LPOP`, `RPOP` - Remove elements from list
- `LRANGE` - Get range of elements
- `LLEN`, `LINDEX` - List information

### 🔣 Set Operations
- `SADD` - Add members to set
- `SMEMBERS` - Get all members
- `SISMEMBER` - Check membership
- `SINTER`, `SUNION`, `SDIFF` - Set operations

### 🗂️ Hash Operations
- `HSET`, `HGET` - Hash field operations
- `HGETALL` - Get all hash fields
- `HMGET` - Get multiple fields
- `HKEYS`, `HVALS` - Get keys/values

### ⏰ Expiration & TTL
- `SETEX` - Set with expiration
- `EXPIRE` - Set expiration on existing key
- `TTL` - Check time to live
- `PERSIST` - Remove expiration

### 🔧 Key Management
- `EXISTS` - Check if key exists
- `KEYS` - Find keys by pattern
- `TYPE` - Get key type
- `RENAME` - Rename keys
- `DEL` - Delete keys

### 🚀 Advanced Operations
- `SCAN` - Iterate through keys efficiently
- `PIPELINE` - Batch operations
- `INFO` - Server information

## Output

The script provides detailed output showing:
- Each operation being performed
- Results and values returned
- Demonstrations of data types and their behaviors
- Performance considerations and best practices

## Cleanup

The script automatically cleans up all demonstration data at the end, so it won't leave test data in your Redis instance.

