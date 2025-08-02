import json
from lambdas.account import app

def test_missing_name():
    event = {'body': json.dumps({})}
    response = app.lambda_handler(event, None)
    assert response['statusCode'] == 400

def test_account_creation():
    event = {'body': json.dumps({'name': 'Alice', 'timestamp': '2025-08-02T10:00:00Z'})}
    response = app.lambda_handler(event, None)
    assert response['statusCode'] == 201
    body = json.loads(response['body'])
    assert 'accountId' in body
