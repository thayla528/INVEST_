"""Serviços de consulta de empresas da B3."""

import requests

from services.auth_service import base_url


# GET: LISTAR EMPRESAS
def listar_empresas(token, page=1):
    if not token:
        return {
            "erro": "Sessão não autenticada."
        }

    url = f"{base_url}/cadastrar_empresa"

    headers = {
        "Authorization": f"Bearer {token}"
    }

    parametros = {
        "page": page
    }

    try:
        resposta = requests.get(
            url,
            headers=headers,
            params=parametros,
            timeout=15
        )

        try:
            resultado = resposta.json()
        except ValueError:
            return {
                "erro": "O servidor retornou uma resposta inválida."
            }

        if not resposta.ok:
            return {
                "erro": resultado.get(
                    "erro",
                    "Não foi possível carregar as empresas."
                ),
                "status_code": resposta.status_code
            }

        return resultado

    except requests.exceptions.Timeout:
        return {
            "erro": "O servidor demorou para responder."
        }

    except requests.exceptions.ConnectionError:
        return {
            "erro": "Não foi possível conectar à API do INVEST."
        }

    except requests.exceptions.RequestException:
        return {
            "erro": "Erro ao consultar as empresas."
        }