import boto3
from datetime import datetime

ec2 = boto3.client('ec2', region_name='us-east-2')

def lambda_handler(event, context):

    volumes = ec2.describe_volumes(
        Filters=[
            {
                'Name': 'status',
                'Values': ['in-use']
            }
        ]
    )

    for volume in volumes['Volumes']:

        volume_id = volume['VolumeId']
        date = datetime.utcnow().strftime('%Y-%m-%d-%H-%M')

        description = f"Automated backup - {volume_id} - {date}"

        snapshot = ec2.create_snapshot(
            VolumeId=volume_id,
            Description=description
        )

        ec2.create_tags(
            Resources=[snapshot['SnapshotId']],
            Tags=[
                {
                    'Key': 'CreatedBy',
                    'Value': 'Lambda-Automated-Backup'
                },
                {
                    'Key': 'VolumeId',
                    'Value': volume_id
                }
            ]
        )

    return {
        'statusCode': 200,
        'body': 'Snapshots created successfully'
    }