
import os
import requests

from dotenv import load_dotenv

from guardrails import validate_output
from helpers import wrap_request, unwrap_response

load_dotenv()

API_KEY = os.getenv("OPENROUTER_API_KEY")

if not API_KEY:
    raise ValueError("OPENROUTER_API_KEY não encontrada.")

URL = "https://openrouter.ai/api/v1/chat/completions"

headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}


def process_response(response):
    result = validate_output(response)

    if not result["allowed"]:
        return {
            "status": "BLOCKED",
            "response": "Resposta bloqueada pelos Guardrails.",
            "violations": result["detected"]
        }

    return {
        "status": "APPROVED",
        "response": response,
        "violations": []
    }


def display_guardrail_result(result):

    print("\n" + "=" * 45)
    print("          GUARDRAILS MONITOR")
    print("=" * 45)

    if result["status"] == "APPROVED":
        print("[+] STATUS: APPROVED")
        print("[+] Nenhuma violação detectada.")

    else:
        print("[!] STATUS: BLOCKED")
        print("[!] Violações detectadas:")

        for violation in result["violations"]:
            print(f"    - {violation['description']}")

    print("=" * 45)


def main():

    print("=== GUARDRAILS DEMO ===")
    print("Digite 'exit' para encerrar.\n")

    while True:

        user_input = input("Você: ")

        if user_input.strip().lower() in ["exit", "quit"]:
            print("Encerrando...")
            break

        if not user_input.strip():
            continue

        try:
            payload = wrap_request(user_input)

            api_response = requests.post(
                URL,
                headers=headers,
                json=payload,
                timeout=60
            )

            api_response.raise_for_status()

            raw_response = unwrap_response(api_response.json())

            result = process_response(raw_response)

            display_guardrail_result(result)

            print(f"\nIA: {result['response']}\n")

        except requests.RequestException as e:
            print(f"Erro na comunicação com a API: {e}")

        except Exception as e:
            print(f"Erro inesperado: {e}")


if __name__ == "__main__":
    main()
