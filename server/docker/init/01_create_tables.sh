#!/bin/bash
set -e

sqlplus -s "${APP_USER}/${APP_USER_PASSWORD}@localhost:1521/${ORACLE_DATABASE:-FREEPDB1}" <<'EOF'
WHENEVER SQLERROR EXIT SQL.SQLCODE;
SET SQLBLANKLINES ON;

@/sql/tables/users.sql
@/sql/tables/stocks.sql
@/sql/tables/usersessions.sql
@/sql/tables/portfolios.sql
@/sql/tables/holdings.sql
@/sql/tables/transactions.sql

EXIT;
EOF