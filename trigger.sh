#!/bin/bash

PROJECT="storied-parser-486510-u1"
INSTANCE_NAME="auto-instance-$(date +%s)"
ZONE="us-central1-a"
TEMPLATE="fastapi-template1"

gcloud config set project $PROJECT

echo "Creating instance: $INSTANCE_NAME from $TEMPLATE"

gcloud compute instances create $INSTANCE_NAME \
--zone=$ZONE \
--source-instance-template=$TEMPLATE

echo "Instance created"