from datetime import datetime, timedelta
import hashlib
import json

class ResearchCache:
    """Enhanced cache with research-specific features"""
    
    def __init__(self, ttl_hours=24):
        self.cache = {}
        self.ttl = timedelta(hours=ttl_hours)
        self.query_history = []  # Track all queries
    
    def get(self, topic, model):
        """Retrieve cached research"""
        key = self._hash_key(topic, model)
        if key in self.cache:
            entry = self.cache[key]
            if datetime.now() < entry['expires']:
                print(f"✅ Cache HIT - {topic}")
                return entry['response']
            else:
                del self.cache[key]  # Expired
        return None
    
    def set(self, topic, model, response):
        """Cache research result"""
        key = self._hash_key(topic, model)
        self.cache[key] = {
            'topic': topic,
            'response': response,
            'model': model,
            'cached_at': datetime.now().isoformat(),
            'expires': datetime.now() + self.ttl
        }
        self.query_history.append({'topic': topic, 'timestamp': datetime.now()})
        print(f"💾 Cached: {topic}")
    
    def _hash_key(self, topic, model):
        content = f"{model}:{topic.strip().lower()}"
        return hashlib.sha256(content.encode()).hexdigest()
    
    def stats(self):
        """Get cache statistics"""
        return {
            'total_cached': len(self.cache),
            'total_queries': len(self.query_history),
            'cache_efficiency': f"{len(self.cache) / max(len(self.query_history), 1) * 100:.1f}%"
        }