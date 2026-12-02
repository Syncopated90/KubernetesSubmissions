#!/usr/bin/env bash
set -e
if [ "$DB_URL" ] && [ "$CLOUD_BACKUP_URL" ] && [ "$DB_BACKUP_FILE" ] && [ "$GCLOUD_KEY" ]
then
    PGPASSWORD="$DB_PASSWORD" \
    pg_dump -v \
    -h "$DB_URL" -p 5432 -U postgres -d todo\
    > $DB_BACKUP_FILE 
    # 1. Save JSON key to a temporary file
    echo "$GCLOUD_KEY" > /tmp/sa-key.json

    # 2. Authenticate the service account
    gcloud auth activate-service-account --key-file=/tmp/sa-key.json

    # 3. Generate an OAuth2 access token
    ACCESS_TOKEN=$(gcloud auth print-access-token)

    # 4. Clean up the key file
    rm /tmp/sa-key.json
    # 5. Execute your curl command with the valid token
    curl -X POST --data-binary @$DB_BACKUP_FILE \
        -H "Authorization: Bearer $ACCESS_TOKEN" \
        -H "Content-Type: application/sql" \
        "$CLOUD_BACKUP_URL"
fi
