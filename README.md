# AWS Lambda Automated EBS Backup

This project automates EBS volume backups using AWS Lambda.

## Features
- Creates snapshot of in-use volumes
- Runs every hour using EventBridge
- Automatic snapshot naming

## Region
us-east-2 (Ohio)

## Schedule
rate(1 hour)