from core.cache import ResearchCache
from core.budget import ResearchBudget
from core.router import ResearchRouter
from utils.token_counter import count_token
from utils.deduplicator import QueryDeduplicator
from models.gemini_client import get_gemini_response
from models.openai_client import get_openai_response
import datetime

class AIResearchAssistant:
    """Complete research assistant combining all techniques"""
    
    def __init__(self, daily_budget=0.02, monthly_budget=0.30):
        self.cache = ResearchCache(ttl_hours=24)
        self.budget = ResearchBudget(daily_limit=daily_budget, monthly_limit=monthly_budget)
        self.router = ResearchRouter()
        self.dedup = QueryDeduplicator()
        self.conversation = []  # Multi-turn support
    
    def research(self, topic, query_type='quick_lookup'):
        """Execute complete research pipeline"""
        
        print(f"\n{'='*60}")
        print(f"🔍 RESEARCHING: {topic}")
        print(f"{'='*60}")

        model_config = self.router.route(topic, query_type)
        model = model_config['model']
        
        # Step 1: Deduplication
        if self.dedup.is_duplicate(topic):
            print("⏭️  Skipping - already researched this topic")
            return self.cache.get(topic, model)
        
        # Step 2: Check cache
        cached = self.cache.get(topic, model)
        if cached:
            return cached
        
        # Step 3: Route to appropriate model
        
        # Step 4: Estimate tokens and cost (YOUR TOKEN COUNTER HERE)
        prompt = f"Research topic: {topic}\nProvide a comprehensive but concise overview."
        estimated_tokens = count_token(prompt, model)
        estimated_cost = (estimated_tokens / 1000) * model_config['cost_per_1k_tokens']
        
        print(f"📊 Estimated tokens: {estimated_tokens}")
        print(f"💰 Estimated cost: ${estimated_cost:.6f}")
        
        # Step 5: Check budget
        if not self.budget.can_afford(estimated_cost):
            print("❌ Budget exceeded - aborting research")
            return None
        
        # Step 6: Call API (YOUR API CALL HERE)
        try:
            response = self._call_api(model_config, prompt)
            
            # Step 7: Update conversation history
            self.conversation.append({
                'role': 'user',
                'content': topic,
                'timestamp': datetime.datetime.now().isoformat()
            })
            self.conversation.append({
                'role': 'assistant',
                'content': response,
                'model': model,
                'cost': estimated_cost
            })
            
            # Step 8: Cache result
            self.cache.set(topic, model, response)
            
            # Step 9: Record budget
            self.budget.record(topic, model, estimated_cost)
            
            return response
            
        except Exception as e:
            print(f"❌ Error: {e}")
            return None
    
    def _call_api(self, model_config, prompt):
        """Call the appropriate API"""
        # Import your API functions from utils
        if model_config['provider'] == 'google':
            # from utils import get_gemini_response
            # return get_gemini_response(prompt)
            return get_gemini_response(prompt)
        elif model_config['provider'] == 'openai':
            # from utils import get_openai_response
            return get_openai_response(prompt)
            # return "[OpenAI API call would happen here]"
    
    def get_stats(self):
        """Show system statistics"""
        return {
            'cache': self.cache.stats(),
            'budget': self.budget.report(),
            'conversation_turns': len(self.conversation)
        }

# Usage Example:
if __name__ == "__main__":
    assistant = AIResearchAssistant(daily_budget=0.02, monthly_budget=0.30)
    
    # Research multiple topics
    results = []
    topics = [
        ("Quantum Entanglement", "deep_analysis"),
        ("What is AI?", "quick_lookup"),
        ("Quantum Entanglement", "deep_analysis"),  # Duplicate - cached
    ]
    
    for topic, query_type in topics:
        response = assistant.research(topic, query_type)
        print(f"\n📝 Research Result for '{topic}':\n{response}\n")
        results.append(response)
    
    # Show statistics
    print("\n" + "="*60)
    print("📈 SESSION STATISTICS")
    print("="*60)
    import json
    stats = assistant.get_stats()
    print(json.dumps(stats, indent=2))