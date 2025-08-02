import os, boto3, json

dynamodb = boto3.resource('dynamodb')
kyc_table = dynamodb.Table(os.environ.get('KYC_TABLE', 'KYCRecords'))
s3 = boto3.client('s3')
bucket = os.environ.get('KYC_DOCS_BUCKET', 'kyc-documents-dev')

def lambda_handler(event, context):
    body = json.loads(event['body'])
    customer_id = body.get('customer_id')
    doc_content = body.get('document', '').encode()  # base64 or direct text
    doc_key = f"{customer_id}/kyc_doc.pdf"

    # Upload a document (simulate KYC upload)
    if doc_content:
        s3.put_object(Bucket=bucket, Key=doc_key, Body=doc_content)
    
    # Retrieve a document (if 'action': 'download')
    if body.get('action') == 'download':
        file_obj = s3.get_object(Bucket=bucket, Key=doc_key)
        # In real API, return file as response
    
    kyc_table.put_item(Item={
        'CustomerId': customer_id,
        'DocKey': doc_key,
        'Status': 'uploaded',
    })
    return {'statusCode': 200, 'body': json.dumps({'docKey': doc_key, 'status': 'uploaded'})}
