<!-- Source: PHP Documentation, php/doc-en, reference/mysqli/mysqli_stmt/next-result.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysqli_stmt::next_result

mysqli_stmt_next_result

Reads the next result from a multiple query

# Description

    bool mysqli_stmt::next_result()

:

    bool mysqli_stmt_next_result(mysqli_stmt $statement)

Reads the next result from a multiple query.

> [!NOTE]
> Prior to PHP 8.1.0, available only with [mysqlnd](#book.mysqlnd).

# Parameters

# Return Values

# Errors/Exceptions

# Changelog

| Version | Description                                             |
|---------|---------------------------------------------------------|
| 8.1.0   | Now also available when linking against libmysqlclient. |

# See Also

mysqli_stmt::more_results, mysqli::multi_query
