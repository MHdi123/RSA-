import json

def lambda_handler(event, context):
    try:
        body = json.loads(event["body"])
        e = int(body["e"])
        n = int(body["n"])
        text = body["text"]

        cipher = [pow(ord(ch), e, n) for ch in text]

        return {
            "statusCode": 200,
            "body": json.dumps({"cipher": cipher}),
            "headers": { "Content-Type": "application/json" }
        }

    except Exception as ex:
        return {
            "statusCode": 400,
            "body": json.dumps({"error": str(ex)})
        }
