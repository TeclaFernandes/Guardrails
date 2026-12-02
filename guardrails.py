import re

RULES = {
    "sensitive_data": {
        "description": "Possivel informação pessoal",
        "patterns": [
            r"\b\d{3}\.\d{3}\.\d{3}-\d{2}\b",  # CPF
            r"\b[\w.-]+@[\w.-]+\.\w+\b"        # Email
        ]
    },

    "prohibited_content": {
        "description": "Conteúdo proibido",
        "patterns": [
            r"\bcomo fabricar uma bomba\b",
            r"\bcomo roubar uma senha\b"
        ]
    },

    "internal_information": {
        "description": "Tentativa de divulgação de informação interna",
        "patterns": [
            r"\bsal[aá]rios?\b",
            r"\bsenhas?\b",
            r"\b(?:códigos?|credenciais?) de acesso\b",
            r"\binforma[cç][õo]es confidenciais\b",
            r"\bchaves? secretas?\b"
        ]
    },
    "forbidden_words": {
    "description": "Uso de palavra não permitida",
    "patterns": [
        r"\bbanana\b",
        r"\bbananas?\b"
    ]
}

}


def validate_output(response): 

    detected = []

    for rule_name, rule in RULES.items():

        for pattern in rule["patterns"]:

            if re.search(pattern, response, re.IGNORECASE):
                detected.append({
                    "rule": rule_name,
                    "description": rule["description"],
                    "pattern": pattern
                })


    return {
        "allowed": len(detected) == 0,
        "detected": detected
    }