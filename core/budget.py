from datetime import datetime

class ResearchBudget:
    """Budget manager tailored for research workflows"""
    
    def __init__(self, daily_limit=0.02, monthly_limit=0.30):
        self.daily_limit = daily_limit
        self.monthly_limit = monthly_limit
        self.daily_spent = 0.0
        self.monthly_spent = 0.0
        self.last_reset = datetime.now().date()
        self.research_log = []  # Track each research query
    
    def can_afford(self, estimated_cost):
        """Check if research can proceed"""
        self._reset_daily_if_needed()
        
        daily_available = self.daily_limit - self.daily_spent
        monthly_available = self.monthly_limit - self.monthly_spent
        
        if estimated_cost > daily_available:
            print(f"⚠️  Daily limit would be exceeded: ${estimated_cost} > ${daily_available}")
            return False
        if estimated_cost > monthly_available:
            print(f"⚠️  Monthly limit would be exceeded: ${estimated_cost} > ${monthly_available}")
            return False
        return True
    
    def record(self, topic, model, actual_cost):
        """Record research expense"""
        self.daily_spent += actual_cost
        self.monthly_spent += actual_cost
        self.research_log.append({
            'topic': topic,
            'model': model,
            'cost': actual_cost,
            'timestamp': datetime.now().isoformat()
        })
        print(f"💰 Cost: ${actual_cost:.6f} | Daily: ${self.daily_spent:.2f}/${self.daily_limit}")
    
    def _reset_daily_if_needed(self):
        if datetime.now().date() > self.last_reset:
            self.daily_spent = 0.0
            self.last_reset = datetime.now().date()
    
    def report(self):
        """Get spending report"""
        return {
            'daily_spent': f"${self.daily_spent:.2f}",
            'monthly_spent': f"${self.monthly_spent:.2f}",
            'daily_remaining': f"${self.daily_limit - self.daily_spent:.2f}",
            'monthly_remaining': f"${self.monthly_limit - self.monthly_spent:.2f}",
            'research_queries': len(self.research_log)
        }