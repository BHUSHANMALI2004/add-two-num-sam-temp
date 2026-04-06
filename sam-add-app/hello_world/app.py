# add_function/app.py
import json

def lambda_handler(event, context):
    # Read query parameters from URL
    params = event.get("queryStringParameters") or {}
    
    # Get numbers or default to 0
    num1 = int(params.get("a", 0))
    num2 = int(params.get("b", 0))
    
    # Compute sum
    result = num1 + num2
    
    # Return response
    return {
        "statusCode": 200,
        "body": json.dumps({
            "message": f"Sum is {result}"
        }),
    }