# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](http://keepachangelog.com/)
and this project adheres to [Semantic Versioning](http://semver.org/).

Unreleased section should follow [Release Toolkit](https://github.com/newrelic/release-toolkit#render-markdown-and-update-markdown)

## Unreleased

### dependency
- Updated newrelic/nri-f5 to v2.11.10 - [Changelog 🔗](https://github.com/newrelic/nri-f5/releases/tag/v2.11.10)
- Updated newrelic/nri-mongodb to v2.17.0 - [Changelog 🔗](https://github.com/newrelic/nri-mongodb/releases/tag/v2.17.0)
- Updated newrelic/nri-postgresql to v2.34.0 - [Changelog 🔗](https://github.com/newrelic/nri-postgresql/releases/tag/v2.34.0)
- Updated newrelic/nri-nginx to v3.9.5 - [Changelog 🔗](https://github.com/newrelic/nri-nginx/releases/tag/v3.9.5)
- Updated newrelic/nri-mssql to v2.43.0 - [Changelog 🔗](https://github.com/newrelic/nri-mssql/releases/tag/v2.43.0)

## v3.6.10 - 2026-12-17

### ⛓️ Dependencies
- Updated newrelic/nri-nagios to v2.13.9 - [Changelog 🔗](https://github.com/newrelic/nri-nagios/releases/tag/v2.13.9)

## v3.6.9 - 2026-12-16

### ⛓️ Dependencies
- Updated newrelic/infrastructure to v2.3.0 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/2.3.0)

## v3.6.5 - 2026-11-24

### ⛓️ Dependencies
- Updated newrelic/infrastructure to v2.1.3 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/2.1.3)

## v3.6.4 - 2026-11-20

### ⛓️ Dependencies
- Updated newrelic/infrastructure to v2.1.1 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/2.1.1)

## v3.6.0 - 2026-10-29

### 🚀 Enhancements
- Replaced `openjdk8-jre` with `openjdk17-jre-headless` for nri-jmx/nrjmx on amd64 and arm64. This drops the transitive `krb5-libs` dependency (affected by CVE-2026-40355 and CVE-2026-40356). The armv7 image keeps `openjdk8-jre`, the only JRE Alpine provides for that architecture.

## v3.5.5 - 2026-10-22

### ⛓️ Dependencies
- Updated newrelic/nrjmx to v2.15.1 - [Changelog 🔗](https://github.com/newrelic/nrjmx/releases/tag/v2.15.1)
- Updated newrelic/nri-apache to v1.18.2 - [Changelog 🔗](https://github.com/newrelic/nri-apache/releases/tag/v1.18.2)
- Updated newrelic/nri-consul to v2.11.7 - [Changelog 🔗](https://github.com/newrelic/nri-consul/releases/tag/v2.11.7)
- Updated newrelic/nri-discovery-kubernetes to v1.15.4 - [Changelog 🔗](https://github.com/newrelic/nri-discovery-kubernetes/releases/tag/v1.15.4)
- Updated newrelic/nri-haproxy to v3.5.3 - [Changelog 🔗](https://github.com/newrelic/nri-haproxy/releases/tag/v3.5.3)
- Updated newrelic/nri-redis to v1.16.1 - [Changelog 🔗](https://github.com/newrelic/nri-redis/releases/tag/v1.16.1)
- Updated newrelic/nri-memcached to v2.9.6 - [Changelog 🔗](https://github.com/newrelic/nri-memcached/releases/tag/v2.9.6)
- Updated newrelic/nri-nagios to v2.13.6 - [Changelog 🔗](https://github.com/newrelic/nri-nagios/releases/tag/v2.13.6)
- Updated newrelic/nri-nginx to v3.9.2 - [Changelog 🔗](https://github.com/newrelic/nri-nginx/releases/tag/v3.9.2)
- Updated newrelic/nri-f5 to v2.11.7 - [Changelog 🔗](https://github.com/newrelic/nri-f5/releases/tag/v2.11.7)
- Updated newrelic/nri-rabbitmq to v2.17.6 - [Changelog 🔗](https://github.com/newrelic/nri-rabbitmq/releases/tag/v2.17.6)
- Updated newrelic/nri-kafka to v3.27.1 - [Changelog 🔗](https://github.com/newrelic/nri-kafka/releases/tag/v3.27.1)
- Updated newrelic/nri-jmx to v3.19.1 - [Changelog 🔗](https://github.com/newrelic/nri-jmx/releases/tag/v3.19.1)
- Updated newrelic/nri-elasticsearch to v6.4.2 - [Changelog 🔗](https://github.com/newrelic/nri-elasticsearch/releases/tag/v6.4.2)
- Updated newrelic/infrastructure to v1.80.6 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/1.80.6)

## v3.5.4 - 2026-10-09

### ⛓️ Dependencies
- Updated newrelic/nri-jmx to v3.19.0 - [Changelog 🔗](https://github.com/newrelic/nri-jmx/releases/tag/v3.19.0)
- Updated newrelic/nri-consul to v2.11.6 - [Changelog 🔗](https://github.com/newrelic/nri-consul/releases/tag/v2.11.6)

## v3.5.3 - 2026-10-08

### ⛓️ Dependencies
- Updated newrelic/nri-mysql to v1.25.0 - [Changelog 🔗](https://github.com/newrelic/nri-mysql/releases/tag/v1.25.0)
- Updated newrelic/nri-elasticsearch to v6.4.1 - [Changelog 🔗](https://github.com/newrelic/nri-elasticsearch/releases/tag/v6.4.1)
- Updated newrelic/nri-nagios to v2.13.5 - [Changelog 🔗](https://github.com/newrelic/nri-nagios/releases/tag/v2.13.5)
- Updated newrelic/nri-kafka to v3.27.0 - [Changelog 🔗](https://github.com/newrelic/nri-kafka/releases/tag/v3.27.0)
- Updated newrelic/nri-mssql to v2.39.0 - [Changelog 🔗](https://github.com/newrelic/nri-mssql/releases/tag/v2.39.0)
- Updated newrelic/nri-redis to v1.16.0 - [Changelog 🔗](https://github.com/newrelic/nri-redis/releases/tag/v1.16.0)
- Updated newrelic/nri-cassandra to v2.26.0 - [Changelog 🔗](https://github.com/newrelic/nri-cassandra/releases/tag/v2.26.0)

## v3.5.2 - 2026-10-05

### ⛓️ Dependencies
- Updated newrelic/nri-nginx to v3.9.1 - [Changelog 🔗](https://github.com/newrelic/nri-nginx/releases/tag/v3.9.1)
- Updated newrelic/nri-couchbase to v2.12.0 - [Changelog 🔗](https://github.com/newrelic/nri-couchbase/releases/tag/v2.12.0)

## v3.5.1 - 2026-10-01

### ⛓️ Dependencies
- Updated newrelic/nri-mssql to v2.38.1 - [Changelog 🔗](https://github.com/newrelic/nri-mssql/releases/tag/v2.38.1)
- Updated newrelic/nri-f5 to v2.11.5 - [Changelog 🔗](https://github.com/newrelic/nri-f5/releases/tag/v2.11.5)
- Updated newrelic/nri-postgresql to v2.32.0 - [Changelog 🔗](https://github.com/newrelic/nri-postgresql/releases/tag/v2.32.0)
- Updated newrelic/nri-haproxy to v3.5.2 - [Changelog 🔗](https://github.com/newrelic/nri-haproxy/releases/tag/v3.5.2)
- Updated newrelic/infrastructure to v1.80.5 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/1.80.5)

## v3.5.0 - 2026-09-21

### 🛡️ Security notices
- Updated newrelic/infrastructure-agent to 1.80.4

### ⛓️ Dependencies
- Updated newrelic/nri-couchbase to v2.11.4 - [Changelog 🔗](https://github.com/newrelic/nri-couchbase/releases/tag/v2.11.4)

## v3.4.0 - 2026-09-16

### 🛡️ Security notices
- Updated newrelic/nrjmx to v2.15.0

## v3.3.44 - 2026-09-16

### ⛓️ Dependencies
- Updated newrelic/nri-postgresql to v2.31.1 - [Changelog 🔗](https://github.com/newrelic/nri-postgresql/releases/tag/v2.31.1)
- Updated newrelic/nri-mysql to v1.24.2 - [Changelog 🔗](https://github.com/newrelic/nri-mysql/releases/tag/v1.24.2)

## v3.3.43 - 2026-09-15

### ⛓️ Dependencies
- Updated newrelic/infrastructure to v1.80.3 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/1.80.3)
- Updated newrelic/nri-kafka to v3.25.0 - [Changelog 🔗](https://github.com/newrelic/nri-kafka/releases/tag/v3.25.0)
- Updated newrelic/nrjmx to v2.14.0 - [Changelog 🔗](https://github.com/newrelic/nrjmx/releases/tag/v2.14.0)

## v3.3.41 - 2026-08-27

### ⛓️ Dependencies
- Updated newrelic/nri-mongodb to v2.15.1 - [Changelog 🔗](https://github.com/newrelic/nri-mongodb/releases/tag/v2.15.1)
- Updated newrelic/nri-kafka to v3.22.0 - [Changelog 🔗](https://github.com/newrelic/nri-kafka/releases/tag/v3.22.0)
- Updated newrelic/nri-cassandra to v2.23.1 - [Changelog 🔗](https://github.com/newrelic/nri-cassandra/releases/tag/v2.23.1)

## v3.3.40 - 2026-08-25

### ⛓️ Dependencies
- Updated newrelic/nri-mongodb to v2.15.0 - [Changelog 🔗](https://github.com/newrelic/nri-mongodb/releases/tag/v2.15.0)
- Updated newrelic/nri-mssql to v2.37.0 - [Changelog 🔗](https://github.com/newrelic/nri-mssql/releases/tag/v2.37.0)
- Updated newrelic/nri-cassandra to v2.23.0 - [Changelog 🔗](https://github.com/newrelic/nri-cassandra/releases/tag/v2.23.0)

## v3.3.39 - 2026-08-13

### ⛓️ Dependencies
- Updated newrelic/infrastructure to v1.79.0 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/1.79.0)

## v3.3.38 - 2026-08-06

### ⛓️ Dependencies
- Updated newrelic/nri-haproxy to v3.5.0 - [Changelog 🔗](https://github.com/newrelic/nri-haproxy/releases/tag/v3.5.0)
- Updated newrelic/nri-cassandra to v2.22.0 - [Changelog 🔗](https://github.com/newrelic/nri-cassandra/releases/tag/v2.22.0)
- Updated newrelic/nri-couchbase to v2.11.2 - [Changelog 🔗](https://github.com/newrelic/nri-couchbase/releases/tag/v2.11.2)
- Updated newrelic/nri-mssql to v2.35.1 - [Changelog 🔗](https://github.com/newrelic/nri-mssql/releases/tag/v2.35.1)

## v3.3.37 - 2026-07-30

### ⛓️ Dependencies
- Updated newrelic/nri-apache to v1.17.3 - [Changelog 🔗](https://github.com/newrelic/nri-apache/releases/tag/v1.17.3)
- Updated newrelic/nri-jmx to v3.16.0 - [Changelog 🔗](https://github.com/newrelic/nri-jmx/releases/tag/v3.16.0)
- Updated newrelic/nri-discovery-kubernetes to v1.15.1 - [Changelog 🔗](https://github.com/newrelic/nri-discovery-kubernetes/releases/tag/v1.15.1)

## v3.3.36 - 2026-07-23

### ⛓️ Dependencies
- Updated newrelic/nri-rabbitmq to v2.17.3 - [Changelog 🔗](https://github.com/newrelic/nri-rabbitmq/releases/tag/v2.17.3)
- Updated newrelic/infrastructure to v1.78.1 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/1.78.1)
- Updated newrelic/nri-cassandra to v2.21.0 - [Changelog 🔗](https://github.com/newrelic/nri-cassandra/releases/tag/v2.21.0)
- Updated newrelic/nri-kafka to v3.21.0 - [Changelog 🔗](https://github.com/newrelic/nri-kafka/releases/tag/v3.21.0)

## v3.3.35 - 2026-07-22

### ⛓️ Dependencies
- Updated newrelic/nrjmx to v2.13.0 - [Changelog 🔗](https://github.com/newrelic/nrjmx/releases/tag/v2.13.0)
- Updated newrelic/nri-nginx to v3.8.3 - [Changelog 🔗](https://github.com/newrelic/nri-nginx/releases/tag/v3.8.3)
- Updated newrelic/nri-f5 to v2.11.3 - [Changelog 🔗](https://github.com/newrelic/nri-f5/releases/tag/v2.11.3)
- Updated newrelic/nri-mysql to v1.23.2 - [Changelog 🔗](https://github.com/newrelic/nri-mysql/releases/tag/v1.23.2)
- Updated newrelic/nri-consul to v2.11.4 - [Changelog 🔗](https://github.com/newrelic/nri-consul/releases/tag/v2.11.4)
- Updated newrelic/nri-memcached to v2.9.3 - [Changelog 🔗](https://github.com/newrelic/nri-memcached/releases/tag/v2.9.3)
- Updated newrelic/nri-redis to v1.15.2 - [Changelog 🔗](https://github.com/newrelic/nri-redis/releases/tag/v1.15.2)
- Updated newrelic/nri-postgresql to v2.29.0 - [Changelog 🔗](https://github.com/newrelic/nri-postgresql/releases/tag/v2.29.0)
- Updated newrelic/nri-elasticsearch to v6.3.2 - [Changelog 🔗](https://github.com/newrelic/nri-elasticsearch/releases/tag/v6.3.2)
- Updated newrelic/nri-haproxy to v3.4.3 - [Changelog 🔗](https://github.com/newrelic/nri-haproxy/releases/tag/v3.4.3)
- Updated newrelic/nri-mongodb to v2.14.2 - [Changelog 🔗](https://github.com/newrelic/nri-mongodb/releases/tag/v2.14.2)
- Updated newrelic/nri-nagios to v2.13.3 - [Changelog 🔗](https://github.com/newrelic/nri-nagios/releases/tag/v2.13.3)
- Updated newrelic/nri-mssql to v2.34.0 - [Changelog 🔗](https://github.com/newrelic/nri-mssql/releases/tag/v2.34.0)

## v3.3.34 - 2026-07-16

### ⛓️ Dependencies
- Updated newrelic/infrastructure to v1.78.0 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/1.78.0)

## v3.3.33 - 2026-07-04

### ⛓️ Dependencies
- Updated newrelic/nri-redis to v1.15.1 - [Changelog 🔗](https://github.com/newrelic/nri-redis/releases/tag/v1.15.1)
- Updated newrelic/nri-apache to v1.17.2 - [Changelog 🔗](https://github.com/newrelic/nri-apache/releases/tag/v1.17.2)
- Updated newrelic/nri-kafka to v3.20.1 - [Changelog 🔗](https://github.com/newrelic/nri-kafka/releases/tag/v3.20.1)

## v3.3.32 - 2026-06-30

### ⛓️ Dependencies
- Updated newrelic/nri-jmx to v3.15.1 - [Changelog 🔗](https://github.com/newrelic/nri-jmx/releases/tag/v3.15.1)
- Updated newrelic/nri-f5 to v2.11.2 - [Changelog 🔗](https://github.com/newrelic/nri-f5/releases/tag/v2.11.2)
- Updated newrelic/nri-postgresql to v2.28.1 - [Changelog 🔗](https://github.com/newrelic/nri-postgresql/releases/tag/v2.28.1)
- Updated newrelic/nri-haproxy to v3.4.2 - [Changelog 🔗](https://github.com/newrelic/nri-haproxy/releases/tag/v3.4.2)

## v3.3.31 - 2026-06-25

### ⛓️ Dependencies
- Updated newrelic/nri-mssql to v2.33.0 - [Changelog 🔗](https://github.com/newrelic/nri-mssql/releases/tag/v2.33.0)
- Updated newrelic/infrastructure to v1.77.0 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/1.77.0)
- Updated newrelic/nri-redis to v1.15.0 - [Changelog 🔗](https://github.com/newrelic/nri-redis/releases/tag/v1.15.0)
- Updated newrelic/nri-consul to v2.11.3 - [Changelog 🔗](https://github.com/newrelic/nri-consul/releases/tag/v2.11.3)
- Updated newrelic/nri-memcached to v2.9.2 - [Changelog 🔗](https://github.com/newrelic/nri-memcached/releases/tag/v2.9.2)
- Updated newrelic/nri-elasticsearch to v6.3.1 - [Changelog 🔗](https://github.com/newrelic/nri-elasticsearch/releases/tag/v6.3.1)
- Updated newrelic/nri-nagios to v2.13.2 - [Changelog 🔗](https://github.com/newrelic/nri-nagios/releases/tag/v2.13.2)
- Updated newrelic/nri-rabbitmq to v2.17.2 - [Changelog 🔗](https://github.com/newrelic/nri-rabbitmq/releases/tag/v2.17.2)
- Updated newrelic/nri-discovery-kubernetes to v1.15.0 - [Changelog 🔗](https://github.com/newrelic/nri-discovery-kubernetes/releases/tag/v1.15.0)
- Updated newrelic/nri-kafka to v3.20.0 - [Changelog 🔗](https://github.com/newrelic/nri-kafka/releases/tag/v3.20.0)
- Updated newrelic/nri-nginx to v3.8.2 - [Changelog 🔗](https://github.com/newrelic/nri-nginx/releases/tag/v3.8.2)
- Updated newrelic/nri-cassandra to v2.20.1 - [Changelog 🔗](https://github.com/newrelic/nri-cassandra/releases/tag/v2.20.1)
- Updated newrelic/nri-couchbase to v2.11.1 - [Changelog 🔗](https://github.com/newrelic/nri-couchbase/releases/tag/v2.11.1)
- Updated newrelic/nri-mongodb to v2.14.1 - [Changelog 🔗](https://github.com/newrelic/nri-mongodb/releases/tag/v2.14.1)
- Updated newrelic/nri-mysql to v1.23.1 - [Changelog 🔗](https://github.com/newrelic/nri-mysql/releases/tag/v1.23.1)

## v3.3.30 - 2026-06-04

### ⛓️ Dependencies
- Updated newrelic/nri-consul to v2.11.2 - [Changelog 🔗](https://github.com/newrelic/nri-consul/releases/tag/v2.11.2)

## v3.3.29 - 2026-06-03

### ⛓️ Dependencies
- Updated newrelic/infrastructure to v1.76.1 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/1.76.1)

## v3.3.28 - 2026-05-27

### ⛓️ Dependencies
- Updated newrelic/infrastructure to v1.76.0 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/1.76.0)
- Updated newrelic/nri-mysql to v1.23.0 - [Changelog 🔗](https://github.com/newrelic/nri-mysql/releases/tag/v1.23.0)
- Updated newrelic/nri-jmx to v3.15.0 - [Changelog 🔗](https://github.com/newrelic/nri-jmx/releases/tag/v3.15.0)

## v3.3.27 - 2026-05-19

### ⛓️ Dependencies
- Updated newrelic/nri-consul to v2.11.1 - [Changelog 🔗](https://github.com/newrelic/nri-consul/releases/tag/v2.11.1)
- Updated newrelic/nri-memcached to v2.9.1 - [Changelog 🔗](https://github.com/newrelic/nri-memcached/releases/tag/v2.9.1)
- Updated newrelic/nri-redis to v1.14.1 - [Changelog 🔗](https://github.com/newrelic/nri-redis/releases/tag/v1.14.1)
- Updated newrelic/nri-discovery-kubernetes to v1.14.3 - [Changelog 🔗](https://github.com/newrelic/nri-discovery-kubernetes/releases/tag/v1.14.3)
- Updated newrelic/nri-haproxy to v3.4.1 - [Changelog 🔗](https://github.com/newrelic/nri-haproxy/releases/tag/v3.4.1)
- Updated newrelic/nri-apache to v1.17.1 - [Changelog 🔗](https://github.com/newrelic/nri-apache/releases/tag/v1.17.1)
- Updated newrelic/nri-elasticsearch to v6.3.0 - [Changelog 🔗](https://github.com/newrelic/nri-elasticsearch/releases/tag/v6.3.0)
- Updated newrelic/nri-nginx to v3.8.1 - [Changelog 🔗](https://github.com/newrelic/nri-nginx/releases/tag/v3.8.1)
- Updated newrelic/nri-f5 to v2.11.1 - [Changelog 🔗](https://github.com/newrelic/nri-f5/releases/tag/v2.11.1)
- Updated newrelic/nri-postgresql to v2.28.0 - [Changelog 🔗](https://github.com/newrelic/nri-postgresql/releases/tag/v2.28.0)
- Updated newrelic/nri-mysql to v1.22.0 - [Changelog 🔗](https://github.com/newrelic/nri-mysql/releases/tag/v1.22.0)
- Updated newrelic/nri-mssql to v2.30.0 - [Changelog 🔗](https://github.com/newrelic/nri-mssql/releases/tag/v2.30.0)
- Updated newrelic/nri-nagios to v2.13.1 - [Changelog 🔗](https://github.com/newrelic/nri-nagios/releases/tag/v2.13.1)
- Updated newrelic/nri-mongodb to v2.14.0 - [Changelog 🔗](https://github.com/newrelic/nri-mongodb/releases/tag/v2.14.0)
- Updated newrelic/infrastructure to v1.75.0 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/1.75.0)
- Updated newrelic/nri-couchbase to v2.11.0 - [Changelog 🔗](https://github.com/newrelic/nri-couchbase/releases/tag/v2.11.0)
- Updated newrelic/nri-jmx to v3.14.0 - [Changelog 🔗](https://github.com/newrelic/nri-jmx/releases/tag/v3.14.0)
- Updated newrelic/nri-kafka to v3.19.0 - [Changelog 🔗](https://github.com/newrelic/nri-kafka/releases/tag/v3.19.0)
- Updated newrelic/nri-cassandra to v2.20.0 - [Changelog 🔗](https://github.com/newrelic/nri-cassandra/releases/tag/v2.20.0)
- Updated newrelic/nri-rabbitmq to v2.17.1 - [Changelog 🔗](https://github.com/newrelic/nri-rabbitmq/releases/tag/v2.17.1)

## v3.3.26 - 2026-05-04

### ⛓️ Dependencies
- Updated newrelic/infrastructure to v1.74.2 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/1.74.2)

## v3.3.25 - 2026-04-30

### ⛓️ Dependencies
- Updated newrelic/nri-mongodb to v2.13.0 - [Changelog 🔗](https://github.com/newrelic/nri-mongodb/releases/tag/v2.13.0)
- Updated newrelic/nri-haproxy to v3.4.0 - [Changelog 🔗](https://github.com/newrelic/nri-haproxy/releases/tag/v3.4.0)
- Updated newrelic/nri-elasticsearch to v6.2.0 - [Changelog 🔗](https://github.com/newrelic/nri-elasticsearch/releases/tag/v6.2.0)
- Updated newrelic/nri-couchbase to v2.10.0 - [Changelog 🔗](https://github.com/newrelic/nri-couchbase/releases/tag/v2.10.0)
- Updated newrelic/nri-discovery-kubernetes to v1.14.2 - [Changelog 🔗](https://github.com/newrelic/nri-discovery-kubernetes/releases/tag/v1.14.2)
- Updated newrelic/nri-rabbitmq to v2.17.0 - [Changelog 🔗](https://github.com/newrelic/nri-rabbitmq/releases/tag/v2.17.0)
- Updated newrelic/nri-apache to v1.17.0 - [Changelog 🔗](https://github.com/newrelic/nri-apache/releases/tag/v1.17.0)
- Updated newrelic/nri-kafka to v3.18.0 - [Changelog 🔗](https://github.com/newrelic/nri-kafka/releases/tag/v3.18.0)
- Updated newrelic/nri-nginx to v3.8.0 - [Changelog 🔗](https://github.com/newrelic/nri-nginx/releases/tag/v3.8.0)
- Updated newrelic/nri-consul to v2.11.0 - [Changelog 🔗](https://github.com/newrelic/nri-consul/releases/tag/v2.11.0)
- Updated newrelic/nri-postgresql to v2.27.0 - [Changelog 🔗](https://github.com/newrelic/nri-postgresql/releases/tag/v2.27.0)
- Updated newrelic/nri-memcached to v2.9.0 - [Changelog 🔗](https://github.com/newrelic/nri-memcached/releases/tag/v2.9.0)
- Updated newrelic/nri-nagios to v2.13.0 - [Changelog 🔗](https://github.com/newrelic/nri-nagios/releases/tag/v2.13.0)
- Updated newrelic/nri-mysql to v1.21.0 - [Changelog 🔗](https://github.com/newrelic/nri-mysql/releases/tag/v1.21.0)
- Updated newrelic/nri-redis to v1.14.0 - [Changelog 🔗](https://github.com/newrelic/nri-redis/releases/tag/v1.14.0)
- Updated newrelic/nri-jmx to v3.13.0 - [Changelog 🔗](https://github.com/newrelic/nri-jmx/releases/tag/v3.13.0)

## v3.3.24 - 2026-04-28

### ⛓️ Dependencies
- Updated newrelic/nri-postgresql to v2.26.1 - [Changelog 🔗](https://github.com/newrelic/nri-postgresql/releases/tag/v2.26.1)
- Updated newrelic/nri-f5 to v2.11.0 - [Changelog 🔗](https://github.com/newrelic/nri-f5/releases/tag/v2.11.0)

## v3.3.23 - 2026-04-23

### ⛓️ Dependencies
- Updated newrelic/nri-mssql to v2.29.0 - [Changelog 🔗](https://github.com/newrelic/nri-mssql/releases/tag/v2.29.0)
- Updated newrelic/nri-consul to v2.10.1 - [Changelog 🔗](https://github.com/newrelic/nri-consul/releases/tag/v2.10.1)
- Updated newrelic/nri-cassandra to v2.19.0 - [Changelog 🔗](https://github.com/newrelic/nri-cassandra/releases/tag/v2.19.0)
- Updated newrelic/infrastructure to v1.74.1 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/1.74.1)

## v3.3.22 - 2026-04-15

### ⛓️ Dependencies
- Updated newrelic/infrastructure to v1.73.1 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/1.73.1)


## v3.3.21 - 2026-04-09

### ⛓️ Dependencies
- Updated newrelic/infrastructure to v1.73.0 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/1.73.0)

## v3.3.20 - 2026-03-30

### ⛓️ Dependencies
- Updated newrelic/nri-rabbitmq to v2.16.0 - [Changelog 🔗](https://github.com/newrelic/nri-rabbitmq/releases/tag/v2.16.0)
- Updated newrelic/nri-nginx to v3.7.0 - [Changelog 🔗](https://github.com/newrelic/nri-nginx/releases/tag/v3.7.0)
- Updated newrelic/nri-nagios to v2.12.0 - [Changelog 🔗](https://github.com/newrelic/nri-nagios/releases/tag/v2.12.0)
- Updated newrelic/nri-redis to v1.13.0 - [Changelog 🔗](https://github.com/newrelic/nri-redis/releases/tag/v1.13.0)
- Updated newrelic/nrjmx to v2.12.0 - [Changelog 🔗](https://github.com/newrelic/nrjmx/releases/tag/v2.12.0)
- Updated newrelic/nri-mongodb to v2.12.0 - [Changelog 🔗](https://github.com/newrelic/nri-mongodb/releases/tag/v2.12.0)
- Updated newrelic/nri-postgresql to v2.26.0 - [Changelog 🔗](https://github.com/newrelic/nri-postgresql/releases/tag/v2.26.0)
- Updated newrelic/nri-mysql to v1.20.0 - [Changelog 🔗](https://github.com/newrelic/nri-mysql/releases/tag/v1.20.0)
- Updated newrelic/nri-mssql to v2.28.0 - [Changelog 🔗](https://github.com/newrelic/nri-mssql/releases/tag/v2.28.0)
- Updated newrelic/nri-f5 to v2.10.0 - [Changelog 🔗](https://github.com/newrelic/nri-f5/releases/tag/v2.10.0)
- Updated newrelic/nri-apache to v1.16.0 - [Changelog 🔗](https://github.com/newrelic/nri-apache/releases/tag/v1.16.0)
- Updated newrelic/nri-consul to v2.10.0 - [Changelog 🔗](https://github.com/newrelic/nri-consul/releases/tag/v2.10.0)
- Updated newrelic/nri-cassandra to v2.18.0 - [Changelog 🔗](https://github.com/newrelic/nri-cassandra/releases/tag/v2.18.0)
- Updated newrelic/nri-couchbase to v2.9.0 - [Changelog 🔗](https://github.com/newrelic/nri-couchbase/releases/tag/v2.9.0)
- Updated newrelic/nri-discovery-kubernetes to v1.14.0 - [Changelog 🔗](https://github.com/newrelic/nri-discovery-kubernetes/releases/tag/v1.14.0)
- Updated newrelic/nri-haproxy to v3.3.0 - [Changelog 🔗](https://github.com/newrelic/nri-haproxy/releases/tag/v3.3.0)
- Updated newrelic/nri-elasticsearch to v6.1.0 - [Changelog 🔗](https://github.com/newrelic/nri-elasticsearch/releases/tag/v6.1.0)
- Updated newrelic/nri-memcached to v2.8.0 - [Changelog 🔗](https://github.com/newrelic/nri-memcached/releases/tag/v2.8.0)
- Updated newrelic/nri-kafka to v3.17.0 - [Changelog 🔗](https://github.com/newrelic/nri-kafka/releases/tag/v3.17.0)

## v3.3.19 - 2026-03-24

### ⛓️ Dependencies
- Updated newrelic/nri-consul to v2.9.9 - [Changelog 🔗](https://github.com/newrelic/nri-consul/releases/tag/v2.9.9)

## v3.3.18 - 2026-03-13

### ⛓️ Dependencies
- Updated newrelic/infrastructure to v1.72.8 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/1.72.8)
- Updated newrelic/nri-mssql to v2.27.1 - [Changelog 🔗](https://github.com/newrelic/nri-mssql/releases/tag/v2.27.1)

## v3.3.17 - 2026-03-06

### ⛓️ Dependencies
- Updated newrelic/infrastructure to v1.72.7 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/1.72.7)
- Updated newrelic/nrjmx to v2.11.0 - [Changelog 🔗](https://github.com/newrelic/nrjmx/releases/tag/v2.11.0)

## v3.3.16 - 2026-03-02

### ⛓️ Dependencies
- Updated newrelic/infrastructure to v1.72.6 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/1.72.6)

## v3.3.14 - 2026-02-05

### ⛓️ Dependencies
- Updated newrelic/nri-mysql to v1.18.4 - [Changelog 🔗](https://github.com/newrelic/nri-mysql/releases/tag/v1.18.4)
- Updated newrelic/nri-haproxy to v3.2.5 - [Changelog 🔗](https://github.com/newrelic/nri-haproxy/releases/tag/v3.2.5)
- Updated newrelic/nri-elasticsearch to v6 - [Changelog 🔗](https://github.com/newrelic/nri-elasticsearch/releases/tag/v6.0.0)
- Updated newrelic/nri-redis to v1.12.8 - [Changelog 🔗](https://github.com/newrelic/nri-redis/releases/tag/v1.12.8)
- Updated newrelic/nri-apache to v1.15.5 - [Changelog 🔗](https://github.com/newrelic/nri-apache/releases/tag/v1.15.5)

## v3.3.13 - 2026-01-30

### ⛓️ Dependencies
- Updated newrelic/nri-kafka to v3.16.1 - [Changelog 🔗](https://github.com/newrelic/nri-kafka/releases/tag/v3.16.1)
- Updated newrelic/infrastructure to v1.72.1 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/1.72.1)

## v3.3.12 - 2026-01-28

### ⛓️ Dependencies
- Updated newrelic/nri-mysql to v1.18.3 - [Changelog 🔗](https://github.com/newrelic/nri-mysql/releases/tag/v1.18.3)
- Updated newrelic/nri-consul to v2.9.6 - [Changelog 🔗](https://github.com/newrelic/nri-consul/releases/tag/v2.9.6)
- Updated newrelic/nri-discovery-kubernetes to v1.13.8 - [Changelog 🔗](https://github.com/newrelic/nri-discovery-kubernetes/releases/tag/v1.13.8)
- Updated newrelic/infrastructure to v1.72.0 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/1.72.0)

## v3.3.11 - 2026-01-22

### ⛓️ Dependencies
- Updated newrelic/nri-kafka to v3.16.0 - [Changelog 🔗](https://github.com/newrelic/nri-kafka/releases/tag/v3.16.0)

## v3.3.10 - 2026-01-22

### ⛓️ Dependencies
- Updated newrelic/nri-mssql to v2.26.0 - [Changelog 🔗](https://github.com/newrelic/nri-mssql/releases/tag/v2.26.0)

## v3.3.9 - 2026-01-15

### ⛓️ Dependencies
- Updated newrelic/infrastructure to v1.71.4 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/1.71.4)

## v3.3.8 - 2025-12-18

### ⛓️ Dependencies
- Updated newrelic/nri-f5 to v2.9.2 - [Changelog 🔗](https://github.com/newrelic/nri-f5/releases/tag/v2.9.2)
- Updated newrelic/nri-mongodb to v2.10.2 - [Changelog 🔗](https://github.com/newrelic/nri-mongodb/releases/tag/v2.10.2)
- Updated newrelic/nri-discovery-kubernetes to v1.13.7 - [Changelog 🔗](https://github.com/newrelic/nri-discovery-kubernetes/releases/tag/v1.13.7)
- Updated newrelic/nri-jmx to v3.11.2 - [Changelog 🔗](https://github.com/newrelic/nri-jmx/releases/tag/v3.11.2)

## v3.3.7 - 2025-12-18

### ⛓️ Dependencies
- Updated newrelic/infrastructure to v1.71.3 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/1.71.3)
- Updated newrelic/nri-consul to v2.9.5 - [Changelog 🔗](https://github.com/newrelic/nri-consul/releases/tag/v2.9.5)
- Updated newrelic/nri-mysql to v1.18.2 - [Changelog 🔗](https://github.com/newrelic/nri-mysql/releases/tag/v1.18.2)
- Updated newrelic/nri-memcached to v2.7.4 - [Changelog 🔗](https://github.com/newrelic/nri-memcached/releases/tag/v2.7.4)
- Updated newrelic/nri-redis to v1.12.7 - [Changelog 🔗](https://github.com/newrelic/nri-redis/releases/tag/v1.12.7)
- Updated newrelic/nri-apache to v1.15.4 - [Changelog 🔗](https://github.com/newrelic/nri-apache/releases/tag/v1.15.4)
- Updated newrelic/nri-postgresql to v2.23.0 - [Changelog 🔗](https://github.com/newrelic/nri-postgresql/releases/tag/v2.23.0)
- Updated newrelic/nri-haproxy to v3.2.4 - [Changelog 🔗](https://github.com/newrelic/nri-haproxy/releases/tag/v3.2.4)
- Updated newrelic/nri-nagios to v2.11.4 - [Changelog 🔗](https://github.com/newrelic/nri-nagios/releases/tag/v2.11.4)
- Updated newrelic/nri-elasticsearch to v5.4.6 - [Changelog 🔗](https://github.com/newrelic/nri-elasticsearch/releases/tag/v5.4.6)
- Updated newrelic/nri-couchbase to v2.8.4 - [Changelog 🔗](https://github.com/newrelic/nri-couchbase/releases/tag/v2.8.4)
- Updated newrelic/nri-rabbitmq to v2.15.4 - [Changelog 🔗](https://github.com/newrelic/nri-rabbitmq/releases/tag/v2.15.4)
- Updated newrelic/nri-mssql to v2.25.2 - [Changelog 🔗](https://github.com/newrelic/nri-mssql/releases/tag/v2.25.2)
- Updated newrelic/nri-kafka to v3.15.2 - [Changelog 🔗](https://github.com/newrelic/nri-kafka/releases/tag/v3.15.2)
- Updated newrelic/nri-cassandra to v2.16.1 - [Changelog 🔗](https://github.com/newrelic/nri-cassandra/releases/tag/v2.16.1)
- Updated newrelic/nri-nginx to v3.6.4 - [Changelog 🔗](https://github.com/newrelic/nri-nginx/releases/tag/v3.6.4)

## v3.3.6 - 2025-10-30

### ⛓️ Dependencies
- Updated newrelic/nrjmx to v2.10.2 - [Changelog 🔗](https://github.com/newrelic/nrjmx/releases/tag/v2.10.2)
- Updated newrelic/nri-mssql to v2.22.0 - [Changelog 🔗](https://github.com/newrelic/nri-mssql/releases/tag/v2.22.0)
- Updated newrelic/infrastructure to v1.71.0 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/1.71.0)

## v3.3.5 - 2025-10-07

### ⛓️ Dependencies
- Updated newrelic/nri-mssql to v2.21.1 - [Changelog 🔗](https://github.com/newrelic/nri-mssql/releases/tag/v2.21.1)
- Updated newrelic/nri-redis to v1.12.4 - [Changelog 🔗](https://github.com/newrelic/nri-redis/releases/tag/v1.12.4)

## v3.3.4 - 2025-10-02

### ⛓️ Dependencies
- Updated newrelic/infrastructure to v1.69.0 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/1.69.0)
- Updated newrelic/nri-elasticsearch to v5.4.4 - [Changelog 🔗](https://github.com/newrelic/nri-elasticsearch/releases/tag/v5.4.4)

## v3.3.3 - 2025-09-25

### ⛓️ Dependencies
- Updated newrelic/nri-discovery-kubernetes to v1.13.4 - [Changelog 🔗](https://github.com/newrelic/nri-discovery-kubernetes/releases/tag/v1.13.4)
- Updated newrelic/nri-postgresql to v2.21.0 - [Changelog 🔗](https://github.com/newrelic/nri-postgresql/releases/tag/v2.21.0)

## v3.3.2 - 2025-09-19

### 🐞 Bug fixes
- Fixed publishing for FIPS pre releases and releases

## v3.3.1 - 2025-09-18

### ⛓️ Dependencies
- Updated newrelic/nri-discovery-kubernetes to v1.13.3 - [Changelog 🔗](https://github.com/newrelic/nri-discovery-kubernetes/releases/tag/v1.13.3)
- Updated newrelic/nri-mssql to v2.21.0 - [Changelog 🔗](https://github.com/newrelic/nri-mssql/releases/tag/v2.21.0)
- Updated newrelic/infrastructure to v1.68.0 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/1.68.0)

## v3.3.0 - 2025-09-16

### 🚀 Enhancements
- Added support for a FIPS compatible infrastructure bundle image

## v3.2.86 - 2025-09-11

### ⛓️ Dependencies
- Updated newrelic/nri-cassandra to v2.15.0 - [Changelog 🔗](https://github.com/newrelic/nri-cassandra/releases/tag/v2.15.0)
- Updated newrelic/nri-discovery-kubernetes to v1.13.2 - [Changelog 🔗](https://github.com/newrelic/nri-discovery-kubernetes/releases/tag/v1.13.2)
- Updated newrelic/nri-kafka to v3.14.0 - [Changelog 🔗](https://github.com/newrelic/nri-kafka/releases/tag/v3.14.0)
- Updated newrelic/nri-jmx to v3.10.0 - [Changelog 🔗](https://github.com/newrelic/nri-jmx/releases/tag/v3.10.0)

## v3.2.85 - 2025-09-02

### ⛓️ Dependencies
- Updated newrelic/nri-postgresql to v2.20.1 - [Changelog 🔗](https://github.com/newrelic/nri-postgresql/releases/tag/v2.20.1)
- Updated newrelic/nri-mysql to v1.17.0 - [Changelog 🔗](https://github.com/newrelic/nri-mysql/releases/tag/v1.17.0)
- Updated newrelic/nri-redis to v1.12.3 - [Changelog 🔗](https://github.com/newrelic/nri-redis/releases/tag/v1.12.3)
- Updated newrelic/nri-nagios to v2.11.2 - [Changelog 🔗](https://github.com/newrelic/nri-nagios/releases/tag/v2.11.2)
- Updated newrelic/nri-memcached to v2.7.2 - [Changelog 🔗](https://github.com/newrelic/nri-memcached/releases/tag/v2.7.2)
- Updated newrelic/nri-haproxy to v3.2.2 - [Changelog 🔗](https://github.com/newrelic/nri-haproxy/releases/tag/v3.2.2)
- Updated newrelic/nri-elasticsearch to v5.4.3 - [Changelog 🔗](https://github.com/newrelic/nri-elasticsearch/releases/tag/v5.4.3)
- Updated newrelic/nri-consul to v2.9.3 - [Changelog 🔗](https://github.com/newrelic/nri-consul/releases/tag/v2.9.3)
- Updated newrelic/nri-discovery-kubernetes to v1.13.1 - [Changelog 🔗](https://github.com/newrelic/nri-discovery-kubernetes/releases/tag/v1.13.1)
- Updated newrelic/nri-apache to v1.15.2 - [Changelog 🔗](https://github.com/newrelic/nri-apache/releases/tag/v1.15.2)
- Updated newrelic/nri-nginx to v3.6.2 - [Changelog 🔗](https://github.com/newrelic/nri-nginx/releases/tag/v3.6.2)
- Updated newrelic/nri-kafka to v3.13.3 - [Changelog 🔗](https://github.com/newrelic/nri-kafka/releases/tag/v3.13.3)
- Updated newrelic/nri-cassandra to v2.14.7 - [Changelog 🔗](https://github.com/newrelic/nri-cassandra/releases/tag/v2.14.7)
- Updated newrelic/nri-couchbase to v2.8.2 - [Changelog 🔗](https://github.com/newrelic/nri-couchbase/releases/tag/v2.8.2)
- Updated newrelic/nri-f5 to v2.9.0 - [Changelog 🔗](https://github.com/newrelic/nri-f5/releases/tag/v2.9.0)
- Updated newrelic/nri-mssql to v2.20.3 - [Changelog 🔗](https://github.com/newrelic/nri-mssql/releases/tag/v2.20.3)
- Updated newrelic/nri-rabbitmq to v2.15.2 - [Changelog 🔗](https://github.com/newrelic/nri-rabbitmq/releases/tag/v2.15.2)
- Updated newrelic/infrastructure to v1.67.3 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/1.67.3)
- Updated newrelic/nri-mongodb to v2.9.4 - [Changelog 🔗](https://github.com/newrelic/nri-mongodb/releases/tag/v2.9.4)
- Updated newrelic/nri-jmx to v3.9.0 - [Changelog 🔗](https://github.com/newrelic/nri-jmx/releases/tag/v3.9.0)
- Updated newrelic/nrjmx to v2.10.1 - [Changelog 🔗](https://github.com/newrelic/nrjmx/releases/tag/v2.10.1)

## v3.2.84 - 2025-08-14

### ⛓️ Dependencies
- Updated newrelic/infrastructure to v1.66.1 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/1.66.1)

## v3.2.83 - 2025-08-07

### ⛓️ Dependencies
- Updated newrelic/nri-discovery-kubernetes to v1.13.0 - [Changelog 🔗](https://github.com/newrelic/nri-discovery-kubernetes/releases/tag/v1.13.0)
- Updated newrelic/nri-f5 to v2.8.6 - [Changelog 🔗](https://github.com/newrelic/nri-f5/releases/tag/v2.8.6)
- Updated newrelic/nri-kafka to v3.13.2 - [Changelog 🔗](https://github.com/newrelic/nri-kafka/releases/tag/v3.13.2)
- Updated newrelic/nri-cassandra to v2.14.6 - [Changelog 🔗](https://github.com/newrelic/nri-cassandra/releases/tag/v2.14.6)
- Updated newrelic/nri-postgresql to v2.20.0 - [Changelog 🔗](https://github.com/newrelic/nri-postgresql/releases/tag/v2.20.0)

## v3.2.82 - 2025-07-31

### ⛓️ Dependencies
- Updated newrelic/nri-f5 to v2.8.5 - [Changelog 🔗](https://github.com/newrelic/nri-f5/releases/tag/v2.8.5)

## v3.2.81 - 2025-07-17

### ⛓️ Dependencies
- Updated newrelic/nri-cassandra to v2.14.5 - [Changelog 🔗](https://github.com/newrelic/nri-cassandra/releases/tag/v2.14.5)
- Updated newrelic/nri-kafka to v3.13.1 - [Changelog 🔗](https://github.com/newrelic/nri-kafka/releases/tag/v3.13.1)

## v3.2.80 - 2025-07-16

### ⛓️ Dependencies
- Updated newrelic/nri-f5 to v2.8.4 - [Changelog 🔗](https://github.com/newrelic/nri-f5/releases/tag/v2.8.4)
- Updated newrelic/nri-rabbitmq to v2.15.1 - [Changelog 🔗](https://github.com/newrelic/nri-rabbitmq/releases/tag/v2.15.1)
- Updated newrelic/nri-redis to v1.12.2 - [Changelog 🔗](https://github.com/newrelic/nri-redis/releases/tag/v1.12.2)
- Updated newrelic/nri-discovery-kubernetes to v1.12.0 - [Changelog 🔗](https://github.com/newrelic/nri-discovery-kubernetes/releases/tag/v1.12.0)
- Updated newrelic/nri-kafka to v3.13.0 - [Changelog 🔗](https://github.com/newrelic/nri-kafka/releases/tag/v3.13.0)
- Updated newrelic/infrastructure to v1.65.4 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/1.65.4)
- Updated newrelic/nri-mssql to v2.20.0 - [Changelog 🔗](https://github.com/newrelic/nri-mssql/releases/tag/v2.20.0)

## v3.2.79 - 2025-07-10

### ⛓️ Dependencies
- Updated newrelic/nri-jmx to v3.8.2 - [Changelog 🔗](https://github.com/newrelic/nri-jmx/releases/tag/v3.8.2)
- Updated newrelic/nri-consul to v2.9.2 - [Changelog 🔗](https://github.com/newrelic/nri-consul/releases/tag/v2.9.2)
- Updated newrelic/nri-apache to v1.15.1 - [Changelog 🔗](https://github.com/newrelic/nri-apache/releases/tag/v1.15.1)
- Updated newrelic/nri-discovery-kubernetes to v1.11.3 - [Changelog 🔗](https://github.com/newrelic/nri-discovery-kubernetes/releases/tag/v1.11.3)
- Updated newrelic/nri-haproxy to v3.2.1 - [Changelog 🔗](https://github.com/newrelic/nri-haproxy/releases/tag/v3.2.1)
- Updated newrelic/nri-elasticsearch to v5.4.1 - [Changelog 🔗](https://github.com/newrelic/nri-elasticsearch/releases/tag/v5.4.1)
- Updated newrelic/nri-memcached to v2.7.1 - [Changelog 🔗](https://github.com/newrelic/nri-memcached/releases/tag/v2.7.1)
- Updated newrelic/nri-mysql to v1.16.1 - [Changelog 🔗](https://github.com/newrelic/nri-mysql/releases/tag/v1.16.1)
- Updated newrelic/nri-nagios to v2.11.1 - [Changelog 🔗](https://github.com/newrelic/nri-nagios/releases/tag/v2.11.1)
- Updated newrelic/nri-couchbase to v2.8.1 - [Changelog 🔗](https://github.com/newrelic/nri-couchbase/releases/tag/v2.8.1)
- Updated newrelic/nri-kafka to v3.12.1 - [Changelog 🔗](https://github.com/newrelic/nri-kafka/releases/tag/v3.12.1)
- Updated newrelic/nri-mssql to v2.19.1 - [Changelog 🔗](https://github.com/newrelic/nri-mssql/releases/tag/v2.19.1)
- Updated newrelic/nri-nginx to v3.6.1 - [Changelog 🔗](https://github.com/newrelic/nri-nginx/releases/tag/v3.6.1)
- Updated newrelic/nri-postgresql to v2.19.2 - [Changelog 🔗](https://github.com/newrelic/nri-postgresql/releases/tag/v2.19.2)
- Updated newrelic/nri-cassandra to v2.14.4 - [Changelog 🔗](https://github.com/newrelic/nri-cassandra/releases/tag/v2.14.4)
- Updated newrelic/nri-mongodb to v2.9.3 - [Changelog 🔗](https://github.com/newrelic/nri-mongodb/releases/tag/v2.9.3)

## v3.2.78 - 2025-07-03

### ⛓️ Dependencies
- Updated newrelic/nri-mssql to v2.19.0 - [Changelog 🔗](https://github.com/newrelic/nri-mssql/releases/tag/v2.19.0)

## v3.2.77 - 2025-07-01

### ⛓️ Dependencies
- Updated newrelic/nri-postgresql to v2.19.1 - [Changelog 🔗](https://github.com/newrelic/nri-postgresql/releases/tag/v2.19.1)

## v3.2.76 - 2025-06-30

### ⛓️ Dependencies
- Updated newrelic/infrastructure to v1.65.1 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/1.65.1)
- Updated newrelic/nri-mssql to v2.18.2 - [Changelog 🔗](https://github.com/newrelic/nri-mssql/releases/tag/v2.18.2)
- Updated newrelic/nri-kafka to v3.12.0 - [Changelog 🔗](https://github.com/newrelic/nri-kafka/releases/tag/v3.12.0)
- Updated newrelic/nri-mysql to v1.16.0 - [Changelog 🔗](https://github.com/newrelic/nri-mysql/releases/tag/v1.16.0)
- Updated newrelic/nri-postgresql to v2.19.0 - [Changelog 🔗](https://github.com/newrelic/nri-postgresql/releases/tag/v2.19.0)

## v3.2.75 - 2025-06-12

### ⛓️ Dependencies
- Updated newrelic/nri-apache to v1.15.0 - [Changelog 🔗](https://github.com/newrelic/nri-apache/releases/tag/v1.15.0)

## v3.2.74 - 2025-06-05

### ⛓️ Dependencies
- Updated newrelic/nri-consul to v2.9.1 - [Changelog 🔗](https://github.com/newrelic/nri-consul/releases/tag/v2.9.1)

## v3.2.73 - 2025-05-23

### ⛓️ Dependencies
- Updated newrelic/infrastructure to v1.64.0 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/1.64.0)
- Updated newrelic/nri-discovery-kubernetes to v1.11.2 - [Changelog 🔗](https://github.com/newrelic/nri-discovery-kubernetes/releases/tag/v1.11.2)
- Updated newrelic/nri-mssql to v2.18.1 - [Changelog 🔗](https://github.com/newrelic/nri-mssql/releases/tag/v2.18.1)
- Updated newrelic/nri-mysql to v1.15.0 - [Changelog 🔗](https://github.com/newrelic/nri-mysql/releases/tag/v1.15.0)
- Updated newrelic/nri-postgresql to v2.18.0 - [Changelog 🔗](https://github.com/newrelic/nri-postgresql/releases/tag/v2.18.0)

## v3.2.72 - 2025-05-08

### ⛓️ Dependencies
- Updated newrelic/nri-kafka to v3.11.0 - [Changelog 🔗](https://github.com/newrelic/nri-kafka/releases/tag/v3.11.0)
- Updated newrelic/nri-mssql to v2.18.0 - [Changelog 🔗](https://github.com/newrelic/nri-mssql/releases/tag/v2.18.0)

## v3.2.71 - 2025-04-03

### ⛓️ Dependencies
- Updated newrelic/infrastructure to v1.63.1 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/1.63.1)
- Updated newrelic/nri-discovery-kubernetes to v1.11.1 - [Changelog 🔗](https://github.com/newrelic/nri-discovery-kubernetes/releases/tag/v1.11.1)
- Updated newrelic/nri-mssql to v2.17.2 - [Changelog 🔗](https://github.com/newrelic/nri-mssql/releases/tag/v2.17.2)
- Updated newrelic/nri-apache to v1.14.0 - [Changelog 🔗](https://github.com/newrelic/nri-apache/releases/tag/v1.14.0)
- Updated newrelic/nri-consul to v2.9.0 - [Changelog 🔗](https://github.com/newrelic/nri-consul/releases/tag/v2.9.0)
- Updated newrelic/nri-couchbase to v2.8.0 - [Changelog 🔗](https://github.com/newrelic/nri-couchbase/releases/tag/v2.8.0)
- Updated newrelic/nri-haproxy to v3.2.0 - [Changelog 🔗](https://github.com/newrelic/nri-haproxy/releases/tag/v3.2.0)
- Updated newrelic/nri-nagios to v2.11.0 - [Changelog 🔗](https://github.com/newrelic/nri-nagios/releases/tag/v2.11.0)
- Updated newrelic/nri-nginx to v3.6.0 - [Changelog 🔗](https://github.com/newrelic/nri-nginx/releases/tag/v3.6.0)
- Updated newrelic/nri-rabbitmq to v2.15.0 - [Changelog 🔗](https://github.com/newrelic/nri-rabbitmq/releases/tag/v2.15.0)
- Updated newrelic/nri-mysql to v1.14.1 - [Changelog 🔗](https://github.com/newrelic/nri-mysql/releases/tag/v1.14.1)

## v3.2.70 - 2025-03-20

### ⛓️ Dependencies
- Updated newrelic/nri-consul to v2.8.4 - [Changelog 🔗](https://github.com/newrelic/nri-consul/releases/tag/v2.8.4)
- Updated newrelic/nri-memcached to v2.7.0 - [Changelog 🔗](https://github.com/newrelic/nri-memcached/releases/tag/v2.7.0)
- Updated newrelic/nri-apache to v1.13.3 - [Changelog 🔗](https://github.com/newrelic/nri-apache/releases/tag/v1.13.3)
- Updated newrelic/nri-discovery-kubernetes to v1.11.0 - [Changelog 🔗](https://github.com/newrelic/nri-discovery-kubernetes/releases/tag/v1.11.0)
- Updated newrelic/nri-mysql to v1.14.0 - [Changelog 🔗](https://github.com/newrelic/nri-mysql/releases/tag/v1.14.0)

## v3.2.69 - 2025-03-13

### ⛓️ Dependencies
- Updated newrelic/nri-haproxy to v3.1.2 - [Changelog 🔗](https://github.com/newrelic/nri-haproxy/releases/tag/v3.1.2)

## v3.2.68 - 2025-03-06

### ⛓️ Dependencies
- Updated newrelic/infrastructure to v1.62.0 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/1.62.0)
- Updated newrelic/nri-mssql to v2.17.0 - [Changelog 🔗](https://github.com/newrelic/nri-mssql/releases/tag/v2.17.0)
- Updated newrelic/nri-postgresql to v2.17.1 - [Changelog 🔗](https://github.com/newrelic/nri-postgresql/releases/tag/v2.17.1)
- Updated newrelic/nrjmx to v2.7.0 - [Changelog 🔗](https://github.com/newrelic/nrjmx/releases/tag/v2.7.0)
- Updated newrelic/nri-nginx to v3.5.3 - [Changelog 🔗](https://github.com/newrelic/nri-nginx/releases/tag/v3.5.3)
- Updated newrelic/nri-f5 to v2.8.3 - [Changelog 🔗](https://github.com/newrelic/nri-f5/releases/tag/v2.8.3)
- Updated newrelic/nri-jmx to v3.8.1 - [Changelog 🔗](https://github.com/newrelic/nri-jmx/releases/tag/v3.8.1)
- Updated newrelic/nri-kafka to v3.10.2 - [Changelog 🔗](https://github.com/newrelic/nri-kafka/releases/tag/v3.10.2)

## v3.2.67 - 2025-02-20

### ⛓️ Dependencies
- Updated newrelic/nri-f5 to v2.8.2 - [Changelog 🔗](https://github.com/newrelic/nri-f5/releases/tag/v2.8.2)
- Updated newrelic/nri-jmx to v3.8.0 - [Changelog 🔗](https://github.com/newrelic/nri-jmx/releases/tag/v3.8.0)
- Updated newrelic/nri-cassandra to v2.14.3 - [Changelog 🔗](https://github.com/newrelic/nri-cassandra/releases/tag/v2.14.3)
- Updated newrelic/nri-discovery-kubernetes to v1.10.1 - [Changelog 🔗](https://github.com/newrelic/nri-discovery-kubernetes/releases/tag/v1.10.1)

## v3.2.66 - 2025-02-06

### ⛓️ Dependencies
- Updated newrelic/nri-couchbase to v2.7.3 - [Changelog 🔗](https://github.com/newrelic/nri-couchbase/releases/tag/v2.7.3)
- Updated newrelic/nri-rabbitmq to v2.14.2 - [Changelog 🔗](https://github.com/newrelic/nri-rabbitmq/releases/tag/v2.14.2)
- Updated newrelic/nri-cassandra to v2.14.2 - [Changelog 🔗](https://github.com/newrelic/nri-cassandra/releases/tag/v2.14.2)
- Updated newrelic/nri-nginx to v3.5.2 - [Changelog 🔗](https://github.com/newrelic/nri-nginx/releases/tag/v3.5.2)
- Updated newrelic/nri-mysql to v1.13.0 - [Changelog 🔗](https://github.com/newrelic/nri-mysql/releases/tag/v1.13.0)

## v3.2.65 - 2025-01-30

### ⛓️ Dependencies
- Updated newrelic/nri-kafka to v3.10.1 - [Changelog 🔗](https://github.com/newrelic/nri-kafka/releases/tag/v3.10.1)

## v3.2.64 - 2025-01-28

### ⛓️ Dependencies
- Updated newrelic/nri-jmx to v3.7.2 - [Changelog 🔗](https://github.com/newrelic/nri-jmx/releases/tag/v3.7.2)
- Updated newrelic/infrastructure to v1.60.1 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/1.60.1)
- Updated newrelic/nri-redis to v1.12.1 - [Changelog 🔗](https://github.com/newrelic/nri-redis/releases/tag/v1.12.1)
- Updated newrelic/nri-elasticsearch to v5.4.0 - [Changelog 🔗](https://github.com/newrelic/nri-elasticsearch/releases/tag/v5.4.0)
- Updated newrelic/nri-apache to v1.13.2 - [Changelog 🔗](https://github.com/newrelic/nri-apache/releases/tag/v1.13.2)
- Updated newrelic/nri-memcached to v2.6.2 - [Changelog 🔗](https://github.com/newrelic/nri-memcached/releases/tag/v2.6.2)
- Updated newrelic/nri-mongodb to v2.9.2 - [Changelog 🔗](https://github.com/newrelic/nri-mongodb/releases/tag/v2.9.2)
- Updated newrelic/nri-postgresql to v2.16.1 - [Changelog 🔗](https://github.com/newrelic/nri-postgresql/releases/tag/v2.16.1)
- Updated newrelic/nri-mysql to v1.12.0 - [Changelog 🔗](https://github.com/newrelic/nri-mysql/releases/tag/v1.12.0)
- Updated newrelic/nri-consul to v2.8.3 - [Changelog 🔗](https://github.com/newrelic/nri-consul/releases/tag/v2.8.3)
- Updated newrelic/nri-haproxy to v3.1.1 - [Changelog 🔗](https://github.com/newrelic/nri-haproxy/releases/tag/v3.1.1)
- Updated newrelic/nri-nagios to v2.10.2 - [Changelog 🔗](https://github.com/newrelic/nri-nagios/releases/tag/v2.10.2)

## v3.2.63 - 2025-01-16

### ⛓️ Dependencies
- Updated newrelic/nri-mssql to v2.16.0 - [Changelog 🔗](https://github.com/newrelic/nri-mssql/releases/tag/v2.16.0)
- Updated newrelic/nri-discovery-kubernetes to v1.10.0 - [Changelog 🔗](https://github.com/newrelic/nri-discovery-kubernetes/releases/tag/v1.10.0)
- Updated newrelic/nri-kafka to v3.10.0 - [Changelog 🔗](https://github.com/newrelic/nri-kafka/releases/tag/v3.10.0)
- Updated newrelic/infrastructure to v1.59.2 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/1.59.2)
- Updated newrelic/nri-apache to v1.13.1 - [Changelog 🔗](https://github.com/newrelic/nri-apache/releases/tag/v1.13.1)
- Updated newrelic/nri-cassandra to v2.14.1 - [Changelog 🔗](https://github.com/newrelic/nri-cassandra/releases/tag/v2.14.1)
- Updated newrelic/nri-consul to v2.8.2 - [Changelog 🔗](https://github.com/newrelic/nri-consul/releases/tag/v2.8.2)
- Updated newrelic/nri-couchbase to v2.7.2 - [Changelog 🔗](https://github.com/newrelic/nri-couchbase/releases/tag/v2.7.2)
- Updated newrelic/nri-f5 to v2.8.1 - [Changelog 🔗](https://github.com/newrelic/nri-f5/releases/tag/v2.8.1)
- Updated newrelic/nri-memcached to v2.6.1 - [Changelog 🔗](https://github.com/newrelic/nri-memcached/releases/tag/v2.6.1)
- Updated newrelic/nri-mongodb to v2.9.1 - [Changelog 🔗](https://github.com/newrelic/nri-mongodb/releases/tag/v2.9.1)
- Updated newrelic/nri-mysql to v1.11.1 - [Changelog 🔗](https://github.com/newrelic/nri-mysql/releases/tag/v1.11.1)
- Updated newrelic/nri-nginx to v3.5.1 - [Changelog 🔗](https://github.com/newrelic/nri-nginx/releases/tag/v3.5.1)
- Updated newrelic/nri-rabbitmq to v2.14.1 - [Changelog 🔗](https://github.com/newrelic/nri-rabbitmq/releases/tag/v2.14.1)

## v3.2.62 - 2024-12-05

### ⛓️ Dependencies
- Updated newrelic/nri-postgresql to v2.16.0 - [Changelog 🔗](https://github.com/newrelic/nri-postgresql/releases/tag/v2.16.0)
- Updated newrelic/nri-nagios to v2.10.1 - [Changelog 🔗](https://github.com/newrelic/nri-nagios/releases/tag/v2.10.1)

## v3.2.61 - 2024-11-14

### ⛓️ Dependencies
- Updated newrelic/infrastructure to v1.58.0 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/1.58.0)

## v3.2.60 - 2024-10-31

### ⛓️ Dependencies
- Updated newrelic/nri-consul to v2.8.1 - [Changelog 🔗](https://github.com/newrelic/nri-consul/releases/tag/v2.8.1)

## v3.2.59 - 2024-10-24

### ⛓️ Dependencies
- Updated newrelic/nri-mongodb to v2.9.0 - [Changelog 🔗](https://github.com/newrelic/nri-mongodb/releases/tag/v2.9.0)

## v3.2.58 - 2024-10-22

### ⛓️ Dependencies
- Updated newrelic/nri-apache to v1.13.0 - [Changelog 🔗](https://github.com/newrelic/nri-apache/releases/tag/v1.13.0)
- Updated newrelic/nri-nagios to v2.10.0 - [Changelog 🔗](https://github.com/newrelic/nri-nagios/releases/tag/v2.10.0)

## v3.2.57 - 2024-10-21

### ⛓️ Dependencies
- Updated newrelic/nri-elasticsearch to v5.3.0 - [Changelog 🔗](https://github.com/newrelic/nri-elasticsearch/releases/tag/v5.3.0)
- Updated newrelic/nri-couchbase to v2.7.0 - [Changelog 🔗](https://github.com/newrelic/nri-couchbase/releases/tag/v2.7.0)
- Updated newrelic/nri-rabbitmq to v2.14.0 - [Changelog 🔗](https://github.com/newrelic/nri-rabbitmq/releases/tag/v2.14.0)
- Updated newrelic/nri-f5 to v2.8.0 - [Changelog 🔗](https://github.com/newrelic/nri-f5/releases/tag/v2.8.0)
- Updated newrelic/nri-cassandra to v2.14.0 - [Changelog 🔗](https://github.com/newrelic/nri-cassandra/releases/tag/v2.14.0)
- Updated newrelic/nri-kafka to v3.8.0 - [Changelog 🔗](https://github.com/newrelic/nri-kafka/releases/tag/v3.8.0)
- Updated newrelic/nri-consul to v2.8.0 - [Changelog 🔗](https://github.com/newrelic/nri-consul/releases/tag/v2.8.0)
- Updated newrelic/nri-memcached to v2.6.0 - [Changelog 🔗](https://github.com/newrelic/nri-memcached/releases/tag/v2.6.0)
- Updated newrelic/nri-nginx to v3.5.0 - [Changelog 🔗](https://github.com/newrelic/nri-nginx/releases/tag/v3.5.0)
- Updated newrelic/nri-mysql to v1.11.0 - [Changelog 🔗](https://github.com/newrelic/nri-mysql/releases/tag/v1.11.0)
- Updated newrelic/nri-redis to v1.12.0 - [Changelog 🔗](https://github.com/newrelic/nri-redis/releases/tag/v1.12.0)

## v3.2.56 - 2024-10-17

### ⛓️ Dependencies
- Updated newrelic/nri-postgresql to v2.15.0 - [Changelog 🔗](https://github.com/newrelic/nri-postgresql/releases/tag/v2.15.0)
- Updated newrelic/nri-haproxy to v3.1.0 - [Changelog 🔗](https://github.com/newrelic/nri-haproxy/releases/tag/v3.1.0)
- Updated newrelic/nri-mssql to v2.13.0 - [Changelog 🔗](https://github.com/newrelic/nri-mssql/releases/tag/v2.13.0)

## v3.2.55 - 2024-09-25

### ⛓️ Dependencies
- Updated newrelic/nri-consul to v2.7.15 - [Changelog 🔗](https://github.com/newrelic/nri-consul/releases/tag/v2.7.15)
- Updated newrelic/nri-f5 to v2.7.7 - [Changelog 🔗](https://github.com/newrelic/nri-f5/releases/tag/v2.7.7)
- Updated newrelic/nri-mssql to v2.12.8 - [Changelog 🔗](https://github.com/newrelic/nri-mssql/releases/tag/v2.12.8)
- Updated newrelic/nri-discovery-kubernetes to v1.9.3 - [Changelog 🔗](https://github.com/newrelic/nri-discovery-kubernetes/releases/tag/v1.9.3)
- Updated newrelic/nri-memcached to v2.5.8 - [Changelog 🔗](https://github.com/newrelic/nri-memcached/releases/tag/v2.5.8)
- Updated newrelic/nri-mysql to v1.10.11 - [Changelog 🔗](https://github.com/newrelic/nri-mysql/releases/tag/v1.10.11)
- Updated newrelic/nri-nginx to v3.4.10 - [Changelog 🔗](https://github.com/newrelic/nri-nginx/releases/tag/v3.4.10)
- Updated newrelic/infrastructure to v1.57.2 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/1.57.2)

## v3.2.54 - 2024-09-19

### ⛓️ Dependencies
- Updated newrelic/nri-redis to v1.11.9 - [Changelog 🔗](https://github.com/newrelic/nri-redis/releases/tag/v1.11.9)
- Updated newrelic/nri-apache to v1.12.7 - [Changelog 🔗](https://github.com/newrelic/nri-apache/releases/tag/v1.12.7)
- Updated newrelic/nri-postgresql to v2.14.0 - [Changelog 🔗](https://github.com/newrelic/nri-postgresql/releases/tag/v2.14.0)
- Updated newrelic/nri-nagios to v2.9.7 - [Changelog 🔗](https://github.com/newrelic/nri-nagios/releases/tag/v2.9.7)
- Updated newrelic/nri-mongodb to v2.8.7 - [Changelog 🔗](https://github.com/newrelic/nri-mongodb/releases/tag/v2.8.7)
- Updated newrelic/nri-couchbase to v2.6.8 - [Changelog 🔗](https://github.com/newrelic/nri-couchbase/releases/tag/v2.6.8)
- Updated newrelic/nri-mssql to v2.12.7 - [Changelog 🔗](https://github.com/newrelic/nri-mssql/releases/tag/v2.12.7)
- Updated newrelic/nri-kafka to v3.7.5 - [Changelog 🔗](https://github.com/newrelic/nri-kafka/releases/tag/v3.7.5)
- Updated newrelic/nri-cassandra to v2.13.10 - [Changelog 🔗](https://github.com/newrelic/nri-cassandra/releases/tag/v2.13.10)
- Updated newrelic/nri-rabbitmq to v2.13.9 - [Changelog 🔗](https://github.com/newrelic/nri-rabbitmq/releases/tag/v2.13.9)
- Updated newrelic/nri-nginx to v3.4.9 - [Changelog 🔗](https://github.com/newrelic/nri-nginx/releases/tag/v3.4.9)

## v3.2.53 - 2024-09-16

### ⛓️ Dependencies
- Updated newrelic/infrastructure to v1.57.1 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/1.57.1)
- Updated newrelic/nri-consul to v2.7.14 - [Changelog 🔗](https://github.com/newrelic/nri-consul/releases/tag/v2.7.14)

## v3.2.52 - 2024-09-05

### ⛓️ Dependencies
- Updated newrelic/infrastructure to v1.57.0 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/1.57.0)

## v3.2.51 - 2024-08-20

### ⛓️ Dependencies
- Updated newrelic/infrastructure to v1.56.1 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/1.56.1)
- Updated newrelic/nri-cassandra to v2.13.9 - [Changelog 🔗](https://github.com/newrelic/nri-cassandra/releases/tag/v2.13.9)
- Updated newrelic/nri-mysql to v1.10.10 - [Changelog 🔗](https://github.com/newrelic/nri-mysql/releases/tag/v1.10.10)
- Updated newrelic/nri-nginx to v3.4.8 - [Changelog 🔗](https://github.com/newrelic/nri-nginx/releases/tag/v3.4.8)
- Updated newrelic/nri-postgresql to v2.13.7 - [Changelog 🔗](https://github.com/newrelic/nri-postgresql/releases/tag/v2.13.7)
- Updated newrelic/nri-redis to v1.11.8 - [Changelog 🔗](https://github.com/newrelic/nri-redis/releases/tag/v1.11.8)

## v3.2.50 - 2024-08-08

### ⛓️ Dependencies
- Updated newrelic/nri-mongodb to v2.8.6 - [Changelog 🔗](https://github.com/newrelic/nri-mongodb/releases/tag/v2.8.6)
- Updated newrelic/infrastructure to v1.55.2 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/1.55.2)

## v3.2.49 - 2024-07-25

### ⛓️ Dependencies
- Updated newrelic/infrastructure to v1.55.1 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/1.55.1)
- Updated newrelic/nri-mssql to v2.12.6 - [Changelog 🔗](https://github.com/newrelic/nri-mssql/releases/tag/v2.12.6)
- Updated newrelic/nri-nagios to v2.9.6 - [Changelog 🔗](https://github.com/newrelic/nri-nagios/releases/tag/v2.9.6)
- Updated newrelic/nri-redis to v1.11.7 - [Changelog 🔗](https://github.com/newrelic/nri-redis/releases/tag/v1.11.7)
- Updated newrelic/nri-haproxy to v3.0.2 - [Changelog 🔗](https://github.com/newrelic/nri-haproxy/releases/tag/v3.0.2)
- Updated newrelic/nri-elasticsearch to v5.2.6 - [Changelog 🔗](https://github.com/newrelic/nri-elasticsearch/releases/tag/v5.2.6)
- Updated newrelic/nri-consul to v2.7.13 - [Changelog 🔗](https://github.com/newrelic/nri-consul/releases/tag/v2.7.13)
- Updated newrelic/nri-discovery-kubernetes to v1.9.2 - [Changelog 🔗](https://github.com/newrelic/nri-discovery-kubernetes/releases/tag/v1.9.2)
- Updated newrelic/nri-apache to v1.12.6 - [Changelog 🔗](https://github.com/newrelic/nri-apache/releases/tag/v1.12.6)
- Updated newrelic/nri-memcached to v2.5.7 - [Changelog 🔗](https://github.com/newrelic/nri-memcached/releases/tag/v2.5.7)
- Updated newrelic/nri-cassandra to v2.13.8 - [Changelog 🔗](https://github.com/newrelic/nri-cassandra/releases/tag/v2.13.8)
- Updated newrelic/nri-f5 to v2.7.6 - [Changelog 🔗](https://github.com/newrelic/nri-f5/releases/tag/v2.7.6)
- Updated newrelic/nri-kafka to v3.7.4 - [Changelog 🔗](https://github.com/newrelic/nri-kafka/releases/tag/v3.7.4)
- Updated newrelic/nri-mysql to v1.10.9 - [Changelog 🔗](https://github.com/newrelic/nri-mysql/releases/tag/v1.10.9)
- Updated newrelic/nri-couchbase to v2.6.7 - [Changelog 🔗](https://github.com/newrelic/nri-couchbase/releases/tag/v2.6.7)
- Updated newrelic/nri-rabbitmq to v2.13.8 - [Changelog 🔗](https://github.com/newrelic/nri-rabbitmq/releases/tag/v2.13.8)
- Updated newrelic/nri-nginx to v3.4.7 - [Changelog 🔗](https://github.com/newrelic/nri-nginx/releases/tag/v3.4.7)
- Updated newrelic/nri-postgresql to v2.13.6 - [Changelog 🔗](https://github.com/newrelic/nri-postgresql/releases/tag/v2.13.6)

## v3.2.48 - 2024-07-04

### ⛓️ Dependencies
- Updated newrelic/nri-cassandra to v2.13.7 - [Changelog 🔗](https://github.com/newrelic/nri-cassandra/releases/tag/v2.13.7)
- Updated newrelic/nri-couchbase to v2.6.6 - [Changelog 🔗](https://github.com/newrelic/nri-couchbase/releases/tag/v2.6.6)
- Updated newrelic/nri-rabbitmq to v2.13.7 - [Changelog 🔗](https://github.com/newrelic/nri-rabbitmq/releases/tag/v2.13.7)

## v3.2.47 - 2024-06-27

### ⛓️ Dependencies
- Updated newrelic/nri-mssql to v2.12.5 - [Changelog 🔗](https://github.com/newrelic/nri-mssql/releases/tag/v2.12.5)

## v3.2.46 - 2024-06-20

### ⛓️ Dependencies
- Updated newrelic/nri-consul to v2.7.12 - [Changelog 🔗](https://github.com/newrelic/nri-consul/releases/tag/v2.7.12)
- Updated newrelic/infrastructure to v1.53.0 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/1.53.0)

## v3.2.45 - 2024-05-30

### ⛓️ Dependencies
- Updated newrelic/nri-jmx to v3.7.0 - [Changelog 🔗](https://github.com/newrelic/nri-jmx/releases/tag/v3.7.0)
- Updated newrelic/nri-mssql to v2.12.4 - [Changelog 🔗](https://github.com/newrelic/nri-mssql/releases/tag/v2.12.4)

## v3.2.44 - 2024-05-23

### ⛓️ Dependencies
- Updated newrelic/nri-f5 to v2.7.5 - [Changelog 🔗](https://github.com/newrelic/nri-f5/releases/tag/v2.7.5)
- Updated newrelic/nri-consul to v2.7.11 - [Changelog 🔗](https://github.com/newrelic/nri-consul/releases/tag/v2.7.11)
- Updated newrelic/nri-apache to v1.12.5 - [Changelog 🔗](https://github.com/newrelic/nri-apache/releases/tag/v1.12.5)
- Updated newrelic/nri-discovery-kubernetes to v1.9.1 - [Changelog 🔗](https://github.com/newrelic/nri-discovery-kubernetes/releases/tag/v1.9.1)
- Updated newrelic/infrastructure to v1.52.3 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/1.52.3)
- Updated newrelic/nri-couchbase to v2.6.5 - [Changelog 🔗](https://github.com/newrelic/nri-couchbase/releases/tag/v2.6.5)
- Updated newrelic/nri-elasticsearch to v5.2.5 - [Changelog 🔗](https://github.com/newrelic/nri-elasticsearch/releases/tag/v5.2.5)
- Updated newrelic/nri-memcached to v2.5.6 - [Changelog 🔗](https://github.com/newrelic/nri-memcached/releases/tag/v2.5.6)
- Updated newrelic/nri-mongodb to v2.8.5 - [Changelog 🔗](https://github.com/newrelic/nri-mongodb/releases/tag/v2.8.5)
- Updated newrelic/nri-mysql to v1.10.8 - [Changelog 🔗](https://github.com/newrelic/nri-mysql/releases/tag/v1.10.8)
- Updated newrelic/nri-nagios to v2.9.5 - [Changelog 🔗](https://github.com/newrelic/nri-nagios/releases/tag/v2.9.5)
- Updated newrelic/nri-postgresql to v2.13.5 - [Changelog 🔗](https://github.com/newrelic/nri-postgresql/releases/tag/v2.13.5)
- Updated newrelic/nri-rabbitmq to v2.13.6 - [Changelog 🔗](https://github.com/newrelic/nri-rabbitmq/releases/tag/v2.13.6)
- Updated newrelic/nri-redis to v1.11.6 - [Changelog 🔗](https://github.com/newrelic/nri-redis/releases/tag/v1.11.6)

## v3.2.43 - 2024-05-16

### ⛓️ Dependencies
- Updated newrelic/nri-mongodb to v2.8.4 - [Changelog 🔗](https://github.com/newrelic/nri-mongodb/releases/tag/v2.8.4)
- Updated newrelic/nri-cassandra to v2.13.6 - [Changelog 🔗](https://github.com/newrelic/nri-cassandra/releases/tag/v2.13.6)
- Updated newrelic/nri-nginx to v3.4.6 - [Changelog 🔗](https://github.com/newrelic/nri-nginx/releases/tag/v3.4.6)

## v3.2.42 - 2024-05-14

### ⛓️ Dependencies
- Updated newrelic/infrastructure to v1.52.2 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/1.52.2)
- Updated newrelic/nri-discovery-kubernetes to v1.9.0 - [Changelog 🔗](https://github.com/newrelic/nri-discovery-kubernetes/releases/tag/v1.9.0)

## v3.2.41 - 2024-05-09

### ⛓️ Dependencies
- Updated newrelic/nri-couchbase to v2.6.4 - [Changelog 🔗](https://github.com/newrelic/nri-couchbase/releases/tag/v2.6.4)
- Updated newrelic/nri-kafka to v3.7.3 - [Changelog 🔗](https://github.com/newrelic/nri-kafka/releases/tag/v3.7.3)
- Updated newrelic/infrastructure to v1.52.1 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/1.52.1)
- Updated newrelic/nri-discovery-kubernetes to v1.8.0 - [Changelog 🔗](https://github.com/newrelic/nri-discovery-kubernetes/releases/tag/v1.8.0)
- Updated newrelic/nri-postgresql to v2.13.4 - [Changelog 🔗](https://github.com/newrelic/nri-postgresql/releases/tag/v2.13.4)
- Updated newrelic/nri-mongodb to v2.8.3 - [Changelog 🔗](https://github.com/newrelic/nri-mongodb/releases/tag/v2.8.3)
- Updated newrelic/nri-mssql to v2.12.2 - [Changelog 🔗](https://github.com/newrelic/nri-mssql/releases/tag/v2.12.2)

## v3.2.40 - 2024-05-02

### ⛓️ Dependencies
- Updated newrelic/nri-mongodb to v2.8.2 - [Changelog 🔗](https://github.com/newrelic/nri-mongodb/releases/tag/v2.8.2)

## v3.2.39 - 2024-04-25

### ⛓️ Dependencies
- Updated newrelic/nri-f5 to v2.7.4 - [Changelog 🔗](https://github.com/newrelic/nri-f5/releases/tag/v2.7.4)
- Updated newrelic/nri-consul to v2.7.9 - [Changelog 🔗](https://github.com/newrelic/nri-consul/releases/tag/v2.7.9)
- Updated newrelic/nri-mysql to v1.10.7 - [Changelog 🔗](https://github.com/newrelic/nri-mysql/releases/tag/v1.10.7)
- Updated newrelic/nri-memcached to v2.5.5 - [Changelog 🔗](https://github.com/newrelic/nri-memcached/releases/tag/v2.5.5)
- Updated newrelic/nri-redis to v1.11.5 - [Changelog 🔗](https://github.com/newrelic/nri-redis/releases/tag/v1.11.5)
- Updated newrelic/nri-apache to v1.12.4 - [Changelog 🔗](https://github.com/newrelic/nri-apache/releases/tag/v1.12.4)
- Updated newrelic/nri-postgresql to v2.13.3 - [Changelog 🔗](https://github.com/newrelic/nri-postgresql/releases/tag/v2.13.3)
- Updated newrelic/nri-nagios to v2.9.4 - [Changelog 🔗](https://github.com/newrelic/nri-nagios/releases/tag/v2.9.4)
- Updated newrelic/nri-elasticsearch to v5.2.4 - [Changelog 🔗](https://github.com/newrelic/nri-elasticsearch/releases/tag/v5.2.4)
- Updated newrelic/nri-mssql to v2.12.1 - [Changelog 🔗](https://github.com/newrelic/nri-mssql/releases/tag/v2.12.1)
- Updated newrelic/nri-couchbase to v2.6.3 - [Changelog 🔗](https://github.com/newrelic/nri-couchbase/releases/tag/v2.6.3)
- Updated newrelic/nri-rabbitmq to v2.13.5 - [Changelog 🔗](https://github.com/newrelic/nri-rabbitmq/releases/tag/v2.13.5)
- Updated newrelic/nri-kafka to v3.7.2 - [Changelog 🔗](https://github.com/newrelic/nri-kafka/releases/tag/v3.7.2)

## v3.2.38 - 2024-04-18

### ⛓️ Dependencies
- Updated newrelic/nri-haproxy to v3.0.1 - [Changelog 🔗](https://github.com/newrelic/nri-haproxy/releases/tag/v3.0.1)
- Updated newrelic/nri-cassandra to v2.13.5 - [Changelog 🔗](https://github.com/newrelic/nri-cassandra/releases/tag/v2.13.5)
- Updated newrelic/nri-nginx to v3.4.5 - [Changelog 🔗](https://github.com/newrelic/nri-nginx/releases/tag/v3.4.5)

## v3.2.37 - 2024-04-04

### ⛓️ Dependencies
- Updated newrelic/infrastructure to v1.52.0 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/1.52.0)
- Updated newrelic/nri-mysql to v1.10.6 - [Changelog 🔗](https://github.com/newrelic/nri-mysql/releases/tag/v1.10.6)

## v3.2.36 - 2024-03-25

### ⛓️ Dependencies
- Updated newrelic/infrastructure to v1.51.0 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/1.51.0)

## v3.2.35 - 2024-03-21

### ⛓️ Dependencies
- Updated newrelic/nri-nginx to v3.4.4 - [Changelog 🔗](https://github.com/newrelic/nri-nginx/releases/tag/v3.4.4)

## v3.2.34 - 2024-03-14

### ⛓️ Dependencies
- Updated newrelic/nri-haproxy to v3 - [Changelog 🔗](https://github.com/newrelic/nri-haproxy/releases/tag/v3.0.0)
- Updated newrelic/nri-nagios to v2.9.3 - [Changelog 🔗](https://github.com/newrelic/nri-nagios/releases/tag/v2.9.3)
- Updated newrelic/nri-memcached to v2.5.4 - [Changelog 🔗](https://github.com/newrelic/nri-memcached/releases/tag/v2.5.4)
- Updated newrelic/nri-mysql to v1.10.5 - [Changelog 🔗](https://github.com/newrelic/nri-mysql/releases/tag/v1.10.5)
- Updated newrelic/nri-rabbitmq to v2.13.4 - [Changelog 🔗](https://github.com/newrelic/nri-rabbitmq/releases/tag/v2.13.4)

## v3.2.33 - 2024-03-07

### 🐞 Bug fixes
- Updated newrelic/nri-consul to v2.7.8 - [Changelog 🔗](https://github.com/newrelic/nri-consul/releases/tag/v2.7.8)
- Updated newrelic/nri-postgresql to v2.13.2 - [Changelog 🔗](https://github.com/newrelic/nri-postgresql/releases/tag/v2.13.2)

## v3.2.32 - 2024-03-07

### ⛓️ Dependencies
- Updated newrelic/nrjmx to v2.6.0 - [Changelog 🔗](https://github.com/newrelic/nrjmx/releases/tag/v2.6.0)
- Updated newrelic/nri-jmx to v3.6.0 - [Changelog 🔗](https://github.com/newrelic/nri-jmx/releases/tag/v3.6.0)

## v3.2.31 - 2024-02-29

### ⛓️ Dependencies
- Updated newrelic/nri-mssql to v2.12.0 - [Changelog 🔗](https://github.com/newrelic/nri-mssql/releases/tag/v2.12.0)
- Updated newrelic/infrastructure to v1.50.0 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/1.50.0)
- Updated newrelic/nri-apache to v1.12.3 - [Changelog 🔗](https://github.com/newrelic/nri-apache/releases/tag/v1.12.3)
- Updated newrelic/nri-cassandra to v2.13.4 - [Changelog 🔗](https://github.com/newrelic/nri-cassandra/releases/tag/v2.13.4)
- Updated newrelic/nri-mysql to v1.10.4 - [Changelog 🔗](https://github.com/newrelic/nri-mysql/releases/tag/v1.10.4)
- Updated newrelic/nri-postgresql to v2.13.1 - [Changelog 🔗](https://github.com/newrelic/nri-postgresql/releases/tag/v2.13.1)
- Updated newrelic/nri-elasticsearch to v5.2.3 - [Changelog 🔗](https://github.com/newrelic/nri-elasticsearch/releases/tag/v5.2.3)
- Updated newrelic/nri-f5 to v2.7.3 - [Changelog 🔗](https://github.com/newrelic/nri-f5/releases/tag/v2.7.3)
- Updated newrelic/nri-kafka to v3.7.1 - [Changelog 🔗](https://github.com/newrelic/nri-kafka/releases/tag/v3.7.1)
- Updated newrelic/nri-memcached to v2.5.3 - [Changelog 🔗](https://github.com/newrelic/nri-memcached/releases/tag/v2.5.3)
- Updated newrelic/nri-nagios to v2.9.2 - [Changelog 🔗](https://github.com/newrelic/nri-nagios/releases/tag/v2.9.2)
- Updated newrelic/nri-nginx to v3.4.3 - [Changelog 🔗](https://github.com/newrelic/nri-nginx/releases/tag/v3.4.3)
- Updated newrelic/nri-rabbitmq to v2.13.3 - [Changelog 🔗](https://github.com/newrelic/nri-rabbitmq/releases/tag/v2.13.3)
- Updated newrelic/nri-redis to v1.11.4 - [Changelog 🔗](https://github.com/newrelic/nri-redis/releases/tag/v1.11.4)

## v3.2.30 - 2024-02-20

### ⛓️ Dependencies
- Updated newrelic/infrastructure to v1.49.1 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/1.49.1)
- Updated newrelic/nri-jmx to v3.5.1 - [Changelog 🔗](https://github.com/newrelic/nri-jmx/releases/tag/v3.5.1)
- Updated newrelic/nri-mssql to v2.11.0 - [Changelog 🔗](https://github.com/newrelic/nri-mssql/releases/tag/v2.11.0)

## v3.2.29 - 2024-02-01

### ⛓️ Dependencies
- Updated newrelic/nri-apache to v1.12.2 - [Changelog 🔗](https://github.com/newrelic/nri-apache/releases/tag/v1.12.2)
- Updated newrelic/nri-mssql to v2.10.3 - [Changelog 🔗](https://github.com/newrelic/nri-mssql/releases/tag/v2.10.3)
- Updated newrelic/nri-kafka to v3.7.0 - [Changelog 🔗](https://github.com/newrelic/nri-kafka/releases/tag/v3.7.0)

## v3.2.28 - 2024-01-25

### ⛓️ Dependencies
- Updated newrelic/infrastructure to v1.48.4 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/1.48.4)
- Updated newrelic/nri-consul to v2.7.4 - [Changelog 🔗](https://github.com/newrelic/nri-consul/releases/tag/v2.7.4)

## v3.2.27 - 2024-01-18

### ⛓️ Dependencies
- Updated newrelic/infrastructure to v1.48.3 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/1.48.3)

## v3.2.26 - 2023-12-14

### ⛓️ Dependencies
- Updated newrelic/nri-discovery-kubernetes to v1.7.2 - [Changelog 🔗](https://github.com/newrelic/nri-discovery-kubernetes/releases/tag/v1.7.2)
- Updated newrelic/nri-kafka to v3.6.0 - [Changelog 🔗](https://github.com/newrelic/nri-kafka/releases/tag/v3.6.0)
- Updated newrelic/nri-consul to v2.7.3 - [Changelog 🔗](https://github.com/newrelic/nri-consul/releases/tag/v2.7.3)
- Updated newrelic/nri-mssql to v2.10.2 - [Changelog 🔗](https://github.com/newrelic/nri-mssql/releases/tag/v2.10.2)
- Updated newrelic/nri-rabbitmq to v2.13.2 - [Changelog 🔗](https://github.com/newrelic/nri-rabbitmq/releases/tag/v2.13.2)

## v3.2.25 - 2023-11-15

### ⛓️ Dependencies
- Updated newrelic/infrastructure to v1.48.1 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/1.48.1)

## v3.2.24 - 2023-11-02

### ⛓️ Dependencies
- Updated newrelic/nri-kafka to v3.4.9 - [Changelog 🔗](https://github.com/newrelic/nri-kafka/releases/tag/3.4.9)
- Updated newrelic/nri-f5 to v2.7.2 - [Changelog 🔗](https://github.com/newrelic/nri-f5/releases/tag/2.7.2)
- Updated newrelic/nri-memcached to v2.5.1 - [Changelog 🔗](https://github.com/newrelic/nri-memcached/releases/tag/2.5.1)
- Updated newrelic/nri-mysql to v1.10.2 - [Changelog 🔗](https://github.com/newrelic/nri-mysql/releases/tag/1.10.2)
- Updated newrelic/nri-mongodb to v2.8.1 - [Changelog 🔗](https://github.com/newrelic/nri-mongodb/releases/tag/2.8.1)
- Updated newrelic/nri-redis to v1.11.2 - [Changelog 🔗](https://github.com/newrelic/nri-redis/releases/tag/1.11.2)
- Updated newrelic/nri-elasticsearch to v5.2.2 - [Changelog 🔗](https://github.com/newrelic/nri-elasticsearch/releases/tag/5.2.2)
- Updated newrelic/nri-haproxy to v2.5.1 - [Changelog 🔗](https://github.com/newrelic/nri-haproxy/releases/tag/2.5.1)
- Updated newrelic/nri-nagios to v2.9.1 - [Changelog 🔗](https://github.com/newrelic/nri-nagios/releases/tag/2.9.1)

## v3.2.23 - 2023-10-26

### ⛓️ Dependencies
- Updated newrelic/infrastructure to v1.48.0 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/1.48.0)
- Updated newrelic/nri-cassandra to v2.13.2 - [Changelog 🔗](https://github.com/newrelic/nri-cassandra/releases/tag/2.13.2)
- Updated newrelic/nri-couchbase to v2.6.1 - [Changelog 🔗](https://github.com/newrelic/nri-couchbase/releases/tag/2.6.1)

## v3.2.22 - 2023-10-19

### ⛓️ Dependencies
- Updated newrelic/nri-apache to v1.12.1 - [Changelog 🔗](https://github.com/newrelic/nri-apache/releases/tag/1.12.1)

## v3.2.21 - 2023-09-29

### ⛓️ Dependencies
- Updated newrelic/infrastructure to v1.47.2 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/1.47.2)

## v3.2.20 - 2023-09-28

### ⛓️ Dependencies
- Updated newrelic/nri-consul to v2.7.2 - [Changelog 🔗](https://github.com/newrelic/nri-consul/releases/tag/2.7.2)
- Updated newrelic/nri-apache to v1.12.0 - [Changelog 🔗](https://github.com/newrelic/nri-apache/releases/tag/1.12.0)

## v3.2.19 - 2023-09-21

### ⛓️ Dependencies
- Updated newrelic/infrastructure to v1.47.1 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/1.47.1)
- Updated newrelic/nri-postgresql to v2.13.0 - [Changelog 🔗](https://github.com/newrelic/nri-postgresql/releases/tag/2.13.0)

## v3.2.18 - 2023-09-07

### ⛓️ Dependencies
- Updated newrelic/nri-jmx to v3.4.0 - [Changelog 🔗](https://github.com/newrelic/nri-jmx/releases/tag/3.4.0)

## v3.2.17 - 2023-08-31

### ⛓️ Dependencies
- Updated newrelic/infrastructure to v1.47.0 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/1.47.0)
- Updated newrelic/nrjmx to v2.5.0 - [Changelog 🔗](https://github.com/newrelic/nrjmx/releases/tag/2.5.0)

## v3.2.16 - 2023-08-25

### ⛓️ Dependencies
- Updated newrelic/infrastructure to v1.46.0 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/1.46.0)

## v3.2.15 - 2023-08-24

### ⛓️ Dependencies
- Updated newrelic/nri-nginx to v3.4.1 - [Changelog 🔗](https://github.com/newrelic/nri-nginx/releases/tag/3.4.1)
- Updated newrelic/nri-rabbitmq to v2.13.1 - [Changelog 🔗](https://github.com/newrelic/nri-rabbitmq/releases/tag/2.13.1)
- Updated newrelic/nri-f5 to v2.7.1 - [Changelog 🔗](https://github.com/newrelic/nri-f5/releases/tag/2.7.1)

## v3.2.14 - 2023-08-10

### ⛓️ Dependencies
- Updated newrelic/nri-redis to v1.11.1 - [Changelog 🔗](https://github.com/newrelic/nri-redis/releases/tag/1.11.1)
- Updated newrelic/nri-consul to v2.7.1 - [Changelog 🔗](https://github.com/newrelic/nri-consul/releases/tag/2.7.1)
- Updated newrelic/nri-mysql to v1.10.1 - [Changelog 🔗](https://github.com/newrelic/nri-mysql/releases/tag/1.10.1)
- Updated newrelic/nri-postgresql to v2.12.2 - [Changelog 🔗](https://github.com/newrelic/nri-postgresql/releases/tag/2.12.2)
- Updated newrelic/nri-elasticsearch to v5.2.1 - [Changelog 🔗](https://github.com/newrelic/nri-elasticsearch/releases/tag/5.2.1)
- Updated newrelic/nri-mssql to v2.10.1 - [Changelog 🔗](https://github.com/newrelic/nri-mssql/releases/tag/2.10.1)

## v3.2.13 - 2023-08-03

### ⛓️ Dependencies
- Updated newrelic/nri-postgresql to v2.12.1 - [Changelog 🔗](https://github.com/newrelic/nri-postgresql/releases/tag/2.12.1)
- Updated newrelic/nri-consul to v2.7.0 - [Changelog 🔗](https://github.com/newrelic/nri-consul/releases/tag/2.7.0)
- Updated newrelic/nri-elasticsearch to v5.2.0 - [Changelog 🔗](https://github.com/newrelic/nri-elasticsearch/releases/tag/5.2.0)
- Updated newrelic/nri-mssql to v2.10.0 - [Changelog 🔗](https://github.com/newrelic/nri-mssql/releases/tag/2.10.0)
- Updated newrelic/nri-mysql to v1.10.0 - [Changelog 🔗](https://github.com/newrelic/nri-mysql/releases/tag/1.10.0)
- Updated newrelic/nri-rabbitmq to v2.13.0 - [Changelog 🔗](https://github.com/newrelic/nri-rabbitmq/releases/tag/2.13.0)

## v3.2.12 - 2023-07-25

### ⛓️ Dependencies
- Updated newrelic/infrastructure to v1.45.0 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/1.45.0)

## v3.2.11 - 2023-07-20

### ⛓️ Dependencies
- Updated newrelic/infrastructure to v1.44.0 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/1.44.0)
- Updated newrelic/nri-redis to v1.11.0 - [Changelog 🔗](https://github.com/newrelic/nri-redis/releases/tag/1.11.0)
- Updated newrelic/nri-kafka to v3.4.7 - [Changelog 🔗](https://github.com/newrelic/nri-kafka/releases/tag/3.4.7)
- Updated newrelic/nri-cassandra to v2.13.1 - [Changelog 🔗](https://github.com/newrelic/nri-cassandra/releases/tag/2.13.1)
- Updated newrelic/nri-nginx to v3.4.0 - [Changelog 🔗](https://github.com/newrelic/nri-nginx/releases/tag/3.4.0)

## v3.2.10 - 2023-07-13

### ⛓️ Dependencies
- Updated newrelic/infrastructure to v1.43.2 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/1.43.2)
- Updated newrelic/nri-kafka to v3.4.6 - [Changelog 🔗](https://github.com/newrelic/nri-kafka/releases/tag/3.4.6)
- Updated newrelic/nri-postgresql to v2.12.0 - [Changelog 🔗](https://github.com/newrelic/nri-postgresql/releases/tag/2.12.0)

## v3.2.9 - 2023-06-23

### ⛓️ Dependencies
- Updated newrelic/infrastructure to v1.43.1 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/1.43.1)

## v3.2.8 - 2023-06-22

### ⛓️ Dependencies
- Updated newrelic/infrastructure to v1.43.0 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/1.43.0)

## v3.2.7 - 2023-06-09

### ⛓️ Dependencies
- Updated newrelic/infrastructure to v1.42.5 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/1.42.5)

## v3.2.6 - 2023-06-08

### ⛓️ Dependencies
- Updated newrelic/nri-rabbitmq to v2.12.0 - [Changelog 🔗](https://github.com/newrelic/nri-rabbitmq/releases/tag/2.12.0)

## v3.2.5 - 2023-06-07

### ⛓️ Dependencies
- Updated newrelic/infrastructure to v1.42.4 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/1.42.4)
- Updated newrelic/nri-discovery-kubernetes to v1.7.0 - [Changelog 🔗](https://github.com/newrelic/nri-discovery-kubernetes/releases/tag/1.7.0)
- Updated newrelic/nri-apache to v1.11.0 - [Changelog 🔗](https://github.com/newrelic/nri-apache/releases/tag/1.11.0)
- Updated newrelic/nri-nagios to v2.9.0 - [Changelog 🔗](https://github.com/newrelic/nri-nagios/releases/tag/2.9.0)
- Updated newrelic/nri-mongodb to v2.8.0 - [Changelog 🔗](https://github.com/newrelic/nri-mongodb/releases/tag/2.8.0)
- Updated newrelic/nri-couchbase to v2.6.0 - [Changelog 🔗](https://github.com/newrelic/nri-couchbase/releases/tag/2.6.0)
- Updated newrelic/nri-consul to v2.6.0 - [Changelog 🔗](https://github.com/newrelic/nri-consul/releases/tag/2.6.0)
- Updated newrelic/nri-memcached to v2.5.0 - [Changelog 🔗](https://github.com/newrelic/nri-memcached/releases/tag/2.5.0)
- Updated newrelic/nri-elasticsearch to v5.1.0 - [Changelog 🔗](https://github.com/newrelic/nri-elasticsearch/releases/tag/5.1.0)
- Updated newrelic/nri-kafka to v3.4.4 - [Changelog 🔗](https://github.com/newrelic/nri-kafka/releases/tag/3.4.4)
- Updated newrelic/nri-jmx to v3.3.1 - [Changelog 🔗](https://github.com/newrelic/nri-jmx/releases/tag/3.3.1)
- Updated newrelic/nri-f5 to v2.7.0 - [Changelog 🔗](https://github.com/newrelic/nri-f5/releases/tag/2.7.0)
- Updated newrelic/nri-haproxy to v2.5.0 - [Changelog 🔗](https://github.com/newrelic/nri-haproxy/releases/tag/2.5.0)
- Updated newrelic/nri-mssql to v2.9.0 - [Changelog 🔗](https://github.com/newrelic/nri-mssql/releases/tag/2.9.0)
- Updated newrelic/nri-redis to v1.10.0 - [Changelog 🔗](https://github.com/newrelic/nri-redis/releases/tag/1.10.0)
- Updated newrelic/nri-postgresql to v2.11.0 - [Changelog 🔗](https://github.com/newrelic/nri-postgresql/releases/tag/2.11.0)
- Updated newrelic/nri-nginx to v3.3.0 - [Changelog 🔗](https://github.com/newrelic/nri-nginx/releases/tag/3.3.0)
- Updated newrelic/nri-mysql to v1.9.0 - [Changelog 🔗](https://github.com/newrelic/nri-mysql/releases/tag/1.9.0)
- Updated newrelic/nri-discovery-kubernetes to v1.7.1 - [Changelog 🔗](https://github.com/newrelic/nri-discovery-kubernetes/releases/tag/1.7.1)

## v3.2.4 - 2023-06-01

### ⛓️ Dependencies
- Updated newrelic/infrastructure to v1.42.3 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/1.42.3)

## v3.2.3 - 2023-06-01

### ⛓️ Dependencies
- Updated newrelic/infrastructure to v1.42.2 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/1.42.2)

## v3.2.2 - 2023-05-25

### ⛓️ Dependencies
- Updated newrelic/infrastructure to v1.42.1 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/1.42.1)
- Updated newrelic/nri-cassandra to v2.13.0 - [Changelog 🔗](https://github.com/newrelic/nri-cassandra/releases/tag/2.13.0)

## v3.2.1 - 2023-05-22

### ⛓️ Dependencies
- Updated newrelic/infrastructure to v1.42.0 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/1.42.0)

## v3.2.0 - 2023-05-11

### 🚀 Enhancements
- The integration releases are now triggered automatically.

### ⛓️ Dependencies
- Updated newrelic/infrastructure to v1.41.0 - [Changelog 🔗](https://github.com/newrelic/infrastructure-agent/releases/tag/1.41.0)
- Updated newrelic/nri-rabbitmq to v2.11.0 - [Changelog 🔗](https://github.com/newrelic/nri-rabbitmq/releases/tag/2.11.0)
- Updated newrelic/nrjmx to v2.4.0 - [Changelog 🔗](https://github.com/newrelic/nrjmx/releases/tag/2.4.0)
- Updated newrelic/nri-kafka to v3.4.3 - [Changelog 🔗](https://github.com/newrelic/nri-kafka/releases/tag/3.4.3)
