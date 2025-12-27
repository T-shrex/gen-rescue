from openai import OpenAI

client = OpenAI()

FUNCTIONS = [
    {
        "name": "send_sos",
        "description": "Send SOS alert with location",
        "parameters": {
            "type": "object",
            "properties": {
                "latitude": {"type": "number"},
                "longitude": {"type": "number"},
                "urgency": {"type": "string"}
            },
            "required": ["latitude", "longitude", "urgency"]
        }
    }
]


def run_llm(prompt: str):
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "user", "content": prompt}],
        functions=FUNCTIONS,
        function_call="auto"
    )
    return response
