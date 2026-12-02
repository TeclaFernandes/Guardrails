def wrap_request(input):
    return ({
    "model": "openai/gpt-oss-20b",
    "messages": [
        {
            "role": "user",
            "content": f"Gere em poucas palavras a resposta para essa requisição: \n {input}"
        }
    ]
}
)

def unwrap_response(response):
    try:
        return response["choices"][0]["message"]["content"]
        
    except Exception as e:
        raise e