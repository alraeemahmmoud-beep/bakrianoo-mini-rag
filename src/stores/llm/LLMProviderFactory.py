class LLMProviderFactory:
    def __init__(self, settings):
        self.settings = settings

    def create(self, provider):
        # Placeholder implementation
        return MockLLMProvider()

class MockLLMProvider:
    def set_generation_model(self, model_id):
        pass

    def set_embedding_model(self, model_id, embedding_size):
        pass