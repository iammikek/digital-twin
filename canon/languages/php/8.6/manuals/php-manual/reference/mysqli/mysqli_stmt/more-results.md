<!-- Source: PHP Documentation, php/doc-en, reference/mysqli/mysqli_stmt/more-results.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysqli_stmt::more_results

mysqli_stmt_more_results

Check if there are more query results from a multiple query

# Description

    bool mysqli_stmt::more_results()

:

    bool mysqli_stmt_more_results(mysqli_stmt $statement)

Checks if there are more query results from a multiple query.

> [!NOTE]

# Parameters

# Return Values

Returns `true` if more results exist, otherwise `false`.

# See Also

mysqli_stmt::next_result, mysqli::multi_query
