<!-- Source: PHP Documentation, php/doc-en, reference/cubrid/setup.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Installing/Configuring

## Requirements

In order to have these functions available, you must install CUBRID, and compile CUBRID PHP Library with CUBRID support.

## Runtime Configuration

There is no runtime configuration now.

## Resource Types

There are four resource types used in CUBRID. The first one is the link identifier for a database connection, the second is the resource which holds the result of a query, and the last two a resource which holds the query results of BLOB/CLOB data types.

### connection identifier

A connection identifier returned by `cubrid_connect`, `cubrid_connect_with_url`, `cubrid_pconnect` and `cubrid_pconnect_with_url`.

### request identifier

A request identifier returned by `cubrid_prepare` and `cubrid_execute`.

### LOB identifier

A LOB identifier returned by `cubrid_lob_get`.

### LOB2 identifier

A LOB identifier returned by `cubrid_lob2_new` or get from the result set.
