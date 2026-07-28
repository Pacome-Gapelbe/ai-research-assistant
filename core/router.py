class ResearchRouter:
    """Route research queries to optimal models"""
    
    def __init__(self):
        self.models = {
            'quick_lookup': {
                'provider': 'google',
                'model': 'gemini-2.5-flash',
                'cost_per_1k_tokens': 0.10 / 1000,
                'speed': 'fast',
                'best_for': 'Simple facts, definitions, quick summaries'
            },
            'deep_analysis': {
                'provider': 'openai',
                'model': 'gpt-4o-mini',
                'cost_per_1k_tokens': 0.60 / 1000,
                'speed': 'balanced',
                'best_for': 'Comparisons, complex analysis, detailed explanations'
            },
            'expert_research': {
                'provider': 'openai',
                'model': 'gpt-5.4-mini',
                'cost_per_1k_tokens': 0.75 / 1000,
                'speed': 'slow',
                'best_for': 'Advanced research, novel synthesis'
            }
        }
    
    def route(self, topic, query_type='quick_lookup'):
        """Select model based on research type"""
        model_config = self.models.get(query_type, self.models['quick_lookup'])
        
        print(f"\n🚦 Routing '{topic}' → {model_config['model']}")
        print(f"   Best for: {model_config['best_for']}")
        
        return model_config
    
    def suggest_model(self, complexity_score):
        """Auto-suggest model based on complexity"""
        if complexity_score < 3:
            return 'quick_lookup'
        elif complexity_score < 7:
            return 'deep_analysis'
        else:
            return 'expert_research'