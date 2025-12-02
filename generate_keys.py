import json
import math

def lambda_handler(event, context):
    try:
        body = json.loads(event["body"])
        p = int(body["p"])
        q = int(body["q"])

        n = p * q
        phi = (p - 1) * (q - 1)

        e = 65537  

        def egcd(a, b):
            if a == 0:
                return b, 0, 1
            g, y, x = egcd(b % a, a)
            return g, x - (b // a) * y, y

        def modinv(a, m):
            g, x, y = egcd(a, m)
            if g != 1:
                return None
            return x % m

        d = modinv(e, phi)

        return {
            "statusCode": 200,
            "body": json.dumps({
                "e": e,
                "n": n,
                "d": d
            }),
            "headers": { "Content-Type": "application/json" }
        }

    except Exception as ex:
        return {
            "statusCode": 400,
            "body": json.dumps({"error": str(ex)})
        }
