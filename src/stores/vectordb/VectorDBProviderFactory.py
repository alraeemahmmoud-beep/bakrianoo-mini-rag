class VectorDBProviderFactory:
    def __init__(self, config, db_client):
        self.config = config
        self.db_client = db_client

    def create(self, provider):
        # Placeholder implementation
        return MockVectorDBProvider()

class MockVectorDBProvider:
    async def connect(self):
        pass

    async def disconnect(self):
        pass