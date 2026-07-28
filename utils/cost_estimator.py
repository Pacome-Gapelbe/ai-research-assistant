
from utils.token_counter import count_token


def estimate_cost(prompt:str, max_response_tokens = 500, model:str="gpt-4o-mini") -> float:
    """Estimate the cost of a request based on the number of tokens and model pricing."""

    try:

        prompt_tokens = count_token(prompt, model)
        # estimate response will use 70% of the max_response_tokens
        if model == "gpt-4o-mini":
            estimated_response_tokens = int(max_response_tokens * 0.7)
            # GPT-4o-mini pricing:
            cost_per_1k_prompt = (0.15 / 1000)  # $0.15 per 1k prompt tokens
            cost_per_1k_response = (0.60 / 1000)  # $0.60 per 1k response tokens

            prompt_cost = (prompt_tokens / 1000) * cost_per_1k_prompt
            response_cost = (estimated_response_tokens / 1000) * cost_per_1k_response

            return {
                "prompt_tokens": prompt_tokens,
                "estimated_response_tokens": estimated_response_tokens,
                "total_estimated_cost": prompt_cost + response_cost,
                'model': model
            }
        if model == "gemini-2.5-flash":
            estimated_response_tokens = int(max_response_tokens * 0.7)
            # Gemini-2.5-flash pricing:
            cost_per_1k_prompt = (0.10 / 1000)  # $0.10 per 1k prompt tokens
            cost_per_1k_response = (0.40 / 1000)  # $0.40 per 1k response tokens

            prompt_cost = (prompt_tokens / 1000) * cost_per_1k_prompt
            response_cost = (estimated_response_tokens / 1000) * cost_per_1k_response

            return {
                "prompt_tokens": prompt_tokens,
                "estimated_response_tokens": estimated_response_tokens,
                "total_estimated_cost": prompt_cost + response_cost,
                'model': model
            }

    except Exception as e:
        print(f"Cost estimation error: {e}")
        raise