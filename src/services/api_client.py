"""Cliente REST preparado para futura integração autenticada.

Nenhuma rota é declarada aqui: os caminhos e contratos serão adicionados somente
quando o backend Flask correspondente for fornecido. Este cliente não é chamado
pelas telas atuais.
"""

import httpx2 as httpx


class ApiClient:
    def __init__(self, base_url: str, access_token: str | None = None):
        self.base_url = base_url.rstrip("/")
        self.access_token = access_token

    def set_access_token(self, access_token: str | None) -> None:
        self.access_token = access_token

    def headers(self) -> dict[str, str]:
        headers = {"Accept": "application/json"}
        if self.access_token:
            headers["Authorization"] = f"Bearer {self.access_token}"
        return headers

    async def request(self, method: str, path: str, *, json=None, params=None):
        """Executa uma requisição somente quando um serviço de domínio a invocar."""
        url = f"{self.base_url}/{path.lstrip('/')}"
        try:
            async with httpx.AsyncClient(timeout=15) as client:
                response = await client.request(
                    method,
                    url,
                    headers=self.headers(),
                    json=json,
                    params=params,
                )
                response.raise_for_status()
        except httpx.HTTPError as error:
            raise ApiClientError(str(error)) from error
        if not response.content:
            return None
        return response.json()


class ApiClientError(Exception):
    """Falha de transporte ou resposta HTTP não bem-sucedida."""
