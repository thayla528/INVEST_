"""Fronteira futura para empresas, indicadores e cotações, sem rotas presumidas."""

from services.api_client import ApiClient


class MarketService:
    def __init__(self, client: ApiClient):
        self.client = client

    async def request(self, method: str, path: str, *, json=None, params=None):
        return await self.client.request(method, path, json=json, params=params)
