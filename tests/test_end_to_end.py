import json, os
from moto import mock_dynamodb, mock_s3, mock_sqs
import boto3
import pytest
from lambdas.account.app import lambda_handler as account_handler
from lambdas.kyc.app import lambda_handler as kyc_handler
from lambdas.transactions.app import lambda_handler as txn_handler

@mock_dynamodb
@mock_s3
@mock_sqs
def test_e2e_account_kyc_txn():
    # Setup mocks
    ddb = boto3.resource('dynamodb')
    ddb.create_table(TableName='Accounts', KeySchema=[{'AttributeName':'AccountId','KeyType':'HASH'}], AttributeDefinitions=[{'AttributeName':'AccountId','AttributeType':'S'}], BillingMode='PAY_PER_REQUEST')
    ddb.create_table(TableName='KYCRecords', KeySchema=[{'AttributeName':'CustomerId','KeyType':'HASH'}], AttributeDefinitions=[{'AttributeName':'CustomerId','AttributeType':'S'}], BillingMode='PAY_PER_REQUEST')
    ddb.create_table(TableName='Transactions', KeySchema=[{'AttributeName':'TransactionId','KeyType':'HASH'}], AttributeDefinitions=[{'AttributeName':'TransactionId','AttributeType':'S'}], BillingMode='PAY_PER_REQUEST')

    s3 = boto3.client('s3')
    s3.create_bucket(Bucket='kyc-documents-dev')

    # Set envs for lambdas
    os.environ['ACCOUNTS_TABLE'] = "Accounts"
    os.environ['KYC_TABLE'] = "KYCRecords"
    os.environ['TRANSACTIONS_TABLE'] = "Transactions"
    os.environ['KYC_DOCS_BUCKET'] = 'kyc-documents-dev'

    # Flow: Account -> KYC doc upload -> Transaction
    acc_resp = account_handler({'body': json.dumps({'name': 'Eve', 'timestamp': 'now'})}, None)
    acc_id = json.loads(acc_resp['body'])['accountId']

    kyc_resp = kyc_handler({'body': json.dumps({'customer_id': acc_id, 'document': 'sample-pdf-data'})}, None)
    assert kyc_resp['statusCode'] == 200

    txn_resp = txn_handler({'body': json.dumps({'type': 'credit', 'amount': 500, 'accountId': acc_id, 'timestamp': 'now'})}, None)
    assert txn_resp['statusCode'] == 201
