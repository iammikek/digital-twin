<!-- Source: PHP Documentation, php/doc-en, reference/mysqli/mysqli/next-result.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysqli::next_result

mysqli_next_result

Prepare next result from multi_query

# Description

    bool mysqli::next_result()

    bool mysqli_next_result(mysqli $mysql)

Prepares next result set from a previous call to `mysqli_multi_query` which can be retrieved by `mysqli_store_result` or `mysqli_use_result`.

# Parameters

# Return Values

Also returns `false` if the next statement resulted in an error, unlike mysqli_more_results.

# Errors/Exceptions

# Examples

See `mysqli_multi_query`.

# See Also

`mysqli_multi_query`, `mysqli_more_results`, `mysqli_store_result`, `mysqli_use_result`
