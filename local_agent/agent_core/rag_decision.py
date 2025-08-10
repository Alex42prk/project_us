class RAGDecision:
    """
    Минимальный rule-based RAG-движок.
    В реале — получать контекст из логов/DB и передавать LLM.
    """
    def __init__(self):
        # простые правила: (substring, ACTION)
        self.rules = [
            ("ping", "ALLOW"),
            ("hello", "ALLOW"),
            ("secret", "BLOCK"),
        ]

    def decide(self, data: bytes) -> str:
        try:
            text = data.decode(errors="ignore").lower()
        except Exception:
            text = ""
        for pattern, action in self.rules:
            if pattern in text:
                return action
        # default
        return "ALLOW"
