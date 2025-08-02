import os
import boto3
import json
import uuid

dynamodb = boto3.resource('dynamodb')
transactions_table = dynamodb.Table(os.environ.get('TRANSACTIONS_TABLE', 'Transactions'))

def lambda_handler(event, context):
    body = json.loads(event['body'])
    txn_id = str(uuid.uuid4())
    item = {
        'TransactionId': txn_id,
        'Type': body.get('type', 'debit'),
        'Amount': body.get('amount', 0),
        'AccountId': body.get('accountId', 'none'),
        'CreatedAt': body.get('timestamp', '')
    }
    transactions_table.put_item(Item=item)
    return {
        'statusCode': 201,
        'body': json.dumps({'transactionId': txn_id})
    }
