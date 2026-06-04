id="dbm5p0"
cache = {}

def get_cache(key):
    return cache.get(key)

def set_cache(key, value):
    cache[key] = value
