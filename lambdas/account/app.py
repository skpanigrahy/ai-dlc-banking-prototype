import os
import boto3
import json
import uuid

dynamodb = boto3.resource('dynamodb')
accounts_table = dynamodb.Table(os.environ['ACCOUNTS_TABLE'])

def lambda_handler(event, context):
    body = json.loads(event['body'])
    if 'name' not in body:
        return {'statusCode': 400, 'body': json.dumps({'error': 'Missing name field'})}

    account_id = str(uuid.uuid4())
    item = {
        'AccountId': account_id,
        'CustomerName': body['name'],
        'KYCStatus': 'pending',
        'CreatedAt': body.get('timestamp', '')
    }
    
    accounts_table.put_item(Item=item)
    
    return {
        'statusCode': 201,
        'body': json.dumps({'accountId': account_id})
    }
