<!-- Source: PHP Documentation, php/doc-en, reference/mysqli/mysqli/real-query.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysqli::real_query

mysqli_real_query

Execute an SQL query

# Description

    bool mysqli::real_query(string $query)

    bool mysqli_real_query(mysqli $mysql, string $query)

Executes a single query against the database whose result can then be retrieved or stored using the `mysqli_store_result` or `mysqli_use_result` functions.

In order to determine if a given query should return a result set or not, see `mysqli_field_count`.

# Parameters

`query`  
The query string.

# Return Values

# Errors/Exceptions

# See Also

`mysqli_query`, `mysqli_store_result`, `mysqli_use_result`
