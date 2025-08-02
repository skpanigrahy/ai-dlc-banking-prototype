import os
import json
import boto3

dynamodb = boto3.resource('dynamodb')
kyc_table = dynamodb.Table(os.environ.get('KYC_TABLE', 'KYCRecords'))

def lambda_handler(event, context):
    body = json.loads(event['body'])
    customer_id = body.get('customer_id')
    status = "verified" if customer_id else "failed"

    item = {
        'CustomerId': customer_id or "null",
        'Status': status,
        'VerifiedAt': body.get('timestamp', '')
    }

    kyc_table.put_item(Item=item)

    return {
        'statusCode': 200 if status == "verified" else 400,
        'body': json.dumps({'kycStatus': status})
    }
