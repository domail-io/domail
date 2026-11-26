# Configuration Properties Reference

This reference documents the primary configuration parameters in `application.properties` for self-hosted and on-premise instances.

---

## 1. Database Connection & Connection Pooling

```properties
# Primary JDBC connection settings
spring.datasource.url=jdbc:postgresql://localhost:5432/domail
spring.datasource.username=domail_app
spring.datasource.password=${DB_PASSWORD}
spring.datasource.driver-class-name=org.postgresql.Driver

# HikariCP connection pool sizing
spring.datasource.hikari.maximum-pool-size=30
spring.datasource.hikari.minimum-idle=5
spring.datasource.hikari.idle-timeout=300000
spring.datasource.hikari.connection-timeout=20000
spring.datasource.hikari.max-lifetime=1200000
```

---

## 2. Ingestion & Server Settings

```properties
# Server port and SSL
server.port=8443
server.ssl.enabled=true
server.ssl.key-store=/etc/domail/certs/keystore.p12
server.ssl.key-store-password=${KEYSTORE_PASSWORD}
server.ssl.key-store-type=PKCS12

# Ingestion file upload limits (for attachments)
spring.servlet.multipart.max-file-size=25MB
spring.servlet.multipart.max-request-size=30MB
```

---

## 3. Outbound SMTP Delivery Engine

```properties
# Default outbound delivery strategy (DIRECT_MX or SMARTHOST)
domail.delivery.strategy=DIRECT_MX

# External smarthost relay (used if strategy is SMARTHOST)
domail.delivery.smarthost.host=smtp.relay.example.com
domail.delivery.smarthost.port=587
domail.delivery.smarthost.username=relay_user
domail.delivery.smarthost.password=${RELAY_PASSWORD}
domail.delivery.smarthost.starttls.enable=true

# Outbound concurrency and connection pooling
domail.delivery.concurrency.workers=16
domail.delivery.pool.max-connections=50
domail.delivery.timeout.connect-ms=10000
domail.delivery.timeout.read-ms=30000

# Retry policy for transient failures (4xx)
domail.delivery.retry.max-attempts=5
domail.delivery.retry.initial-interval-sec=60
domail.delivery.retry.multiplier=2.0
domail.delivery.retry.max-interval-sec=3600
```

---

## 4. Tracking & Heuristic Filters

```properties
# Base public tracking URL (used for TrackPixel and TrackLink generation)
domail.tracking.base-url=https://mail.example.com/tp

# Secret key used for HMAC-SHA256 URL signing
domail.tracking.hmac-secret=${TRACKING_HMAC_SECRET}

# Minimum seconds before engagement counts as genuine human interaction
domail.tracking.heuristics.min-seconds-after-delivery=30

# Enable automated antispam crawler user-agent filtering
domail.tracking.heuristics.filter-known-bots=true
```

---

## 5. Security & Authentication

```properties
# JWT Signing Key for Management API authentication
domail.auth.jwt.secret=${JWT_SIGNING_SECRET}
domail.auth.jwt.expiration-seconds=86400

# API rate limiting
domail.security.rate-limit.enabled=true
domail.security.rate-limit.requests-per-minute=1200
```
