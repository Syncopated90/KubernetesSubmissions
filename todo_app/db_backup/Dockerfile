# Stage 1: Grab the custom pg_dump and its required libraries from the database image
FROM postgres:19rc2-alpine AS pg-source

# Stage 2: Your backup image (e.g. google/cloud-sdk:alpine)
FROM google/cloud-sdk:alpine

# Copy pg_dump and required shared libraries from the postgres image
COPY --from=pg-source /usr/local/bin/pg_dump /usr/local/bin/pg_dump
COPY --from=pg-source /usr/local/lib/libpq* /usr/local/lib/
RUN apk add --no-cache libpq zlib readline zstd-libs lz4-libs krb5-libs libldap
# Ensure dependencies are available (e.g. libssl, libcrypto)
#RUN apk add --no-cache libpq zlib

WORKDIR /usr/src/app
COPY db_backup.sh .

RUN apk add --no-cache curl
RUN chmod +x db_backup.sh
RUN chmod 775 /usr/src/app -R

CMD ["./db_backup.sh"]