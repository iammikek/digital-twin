<!-- Source: PHP Documentation, php/doc-en, reference/mysqli/mysqli/more-results.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysqli::more_results

mysqli_more_results

Check if there are any more query results from a multi query

# Description

    bool mysqli::more_results()

    bool mysqli_more_results(mysqli $mysql)

Indicates if one or more result sets are available from a previous call to `mysqli_multi_query`.

# Parameters

# Return Values

Returns `true` if one or more result sets (including errors) are available from a previous call to `mysqli_multi_query`, otherwise `false`.

# Examples

See `mysqli_multi_query`.

# See Also

`mysqli_multi_query`, `mysqli_next_result`, `mysqli_store_result`, `mysqli_use_result`
