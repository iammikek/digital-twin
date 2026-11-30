<!-- Source: PHP Documentation, php/doc-en, reference/mysqli/mysqli/reap-async-query.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysqli::reap_async_query

mysqli_reap_async_query

Get result from async query

# Description

    mysqli_result mysqli::reap_async_query()

    mysqli_result mysqli_reap_async_query(mysqli $mysql)

Get result from async query.

> [!NOTE]

# Parameters

# Return Values

Returns `false` on failure. For successful queries which produce a result set, such as `SELECT, SHOW, DESCRIBE` or `EXPLAIN`, `mysqli_reap_async_query` will return a `mysqli_result` object. For other successful queries, `mysqli_reap_async_query` will return `true`.

# Errors/Exceptions

# See Also

`mysqli_poll`
