import json
from urllib.parse import parse_qs


def lambda_handler(event, context):
    query = event.get("queryStringParameters") or {}
    name = query.get("name", "world").strip() or "world"
    body = {"message": f"Hello, {name}!"}

    return {
        "statusCode": 200,
        "headers": {"content-type": "application/json"},
        "body": json.dumps(body),
    }
