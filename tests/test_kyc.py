import json
from lambdas.kyc import app

def test_kyc_success():
    event = {'body': json.dumps({'customer_id': '123', 'timestamp': '2025-08-02T12:00:00Z'})}
    response = app.lambda_handler(event, None)
    assert response['statusCode'] == 200
    body = json.loads(response['body'])
    assert body['kycStatus'] == 'verified'

def test_kyc_failure():
    event = {'body': json.dumps({})}
    response = app.lambda_handler(event, None)
    assert response['statusCode'] == 400
