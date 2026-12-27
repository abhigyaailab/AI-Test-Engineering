#!/bin/sh
# Builds the package for "Distributed Load Testing on AWS". The script must be named locustfile.py.
set -e
cd "$(dirname "$0")/../08-09-locust"
rm -f ../10-aws/aws-load-test.zip
zip -q ../10-aws/aws-load-test.zip locustfile.py
echo "Created modules/10-aws/aws-load-test.zip"
