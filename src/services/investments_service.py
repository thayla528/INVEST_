"""Fronteira de serviço para investimentos; sem endpoints presumidos."""

from services.api_client import ApiClient


class InvestmentsService:
    def __init__(self, client: ApiClient):
        self.client = client

    async def request(self, method: str, path: str, *, json=None, params=None):
        return await self.client.request(method, path, json=json, params=params)
