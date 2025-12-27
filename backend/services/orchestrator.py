from services.llm import chat_with_functions
from services.rag import retrieve_context
from services.urgency import classify_urgency
from services.functions import send_sos, notify_responders
from utils.safety import validate_output
import json


def handle_request(user_text: str, location: dict):
    context = retrieve_context(user_text)
    urgency = classify_urgency(user_text)

    messages = [
        {
            "role": "system",
            "content": (
                "You are an emergency AI assistant. "
                "If the user is in danger, trigger SOS using function calls. "
                "Respond in short, clear steps."
            )
        },
        {
            "role": "user",
            "content": f"""
User message: {user_text}

Location: {location}

Context:
{context}
"""
        }
    ]

    response = chat_with_functions(messages)

    # SDK shape: response.choices[0].message may contain function_call
    choice = response.choices[0]
    msg = getattr(choice, "message", choice.get("message", {}))

    # FUNCTION CALL HANDLING
    function_call = None
    if isinstance(msg, dict):
        function_call = msg.get("function_call")
    else:
        function_call = getattr(msg, "get", lambda k, d=None: d)("function_call", None)

    if function_call:
        name = function_call.get("name")
        args_raw = function_call.get("arguments", "{}")
        try:
            args = json.loads(args_raw)
        except Exception:
            args = {}

        if name == "send_sos":
            return send_sos(**args)

        if name == "notify_responders":
            return notify_responders(**args)

    # Normal AI response
    content = None
    if isinstance(msg, dict):
        content = msg.get("content")
    else:
        content = getattr(msg, "content", None)

    return validate_output(content)
