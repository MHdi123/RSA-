import json

def lambda_handler(event, context):
    try:
        body = json.loads(event["body"])
        d = int(body["d"])
        n = int(body["n"])
        cipher = body["cipher"]

        text = "".join(chr(pow(c, d, n)) for c in cipher)

        return {
            "statusCode": 200,
            "body": json.dumps({"text": text}),
            "headers": { "Content-Type": "application/json" }
        }

    except Exception as ex:
        return {
            "statusCode": 400,
            "body": json.dumps({"error": str(ex)})
        }
