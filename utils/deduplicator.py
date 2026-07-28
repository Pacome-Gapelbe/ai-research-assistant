class QueryDeduplicator:
    def __init__(self):
        self.processed_queries = set()

    def is_duplicate(self, query):
        # Normalize: strip whitespace and lowercase for comparison
        # "What is..." and "what is..." are treated as identical
        normalized_query = query.strip().lower()

        # Check if we've seen this before
        if normalized_query in self.processed_queries:
            print("⏭️  Skipping - already researched this topic")
            return True

        # Remember this query for future checks
        self.processed_queries.add(normalized_query)
        return False