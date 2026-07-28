import tiktoken

def count_token(text:str, model:str="gpt-4o-mini") -> int:
    """Count the number of tokens in a given text for a specific model."""
    try:
        # Handle OpenAI models with tiktoken
        if model.startswith("gpt") or model.startswith("text-"):
            encoding = tiktoken.encoding_for_model(model)
            tokens = encoding.encode(text)
            return len(tokens)
        # Handle Gemini and other models with fallback
        else:
            # Use cl100k_base encoding as a reasonable approximation for non-OpenAI models
            encoding = tiktoken.get_encoding("cl100k_base")
            tokens = encoding.encode(text)
            return len(tokens)
    except Exception as e:
        print(f"Token counting error: {e}")
        # Fallback: rough estimate (4 chars ≈ 1 token)
        return len(text) // 4 + 1