<!-- Source: PHP Documentation, php/doc-en, reference/pgsql/functions/pg-query-params.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pg_query_params

Submits a command to the server and waits for the result, with the ability to pass parameters separately from the SQL command text

# Description

    PgSql\Result pg_query_params([PgSql\Connection $connection], string $query, array $params)

Submits a command to the server and waits for the result, with the ability to pass parameters separately from the SQL command text.

`pg_query_params` is like `pg_query`, but offers additional functionality: parameter values can be specified separately from the command string proper.

If parameters are used, they are referred to in the `query` string as \$1, \$2, etc. The same parameter may appear more than once in the `query`; the same value will be used in that case. `params` specifies the actual values of the parameters. A `null` value in this array means the corresponding parameter is SQL `NULL`.

The primary advantage of `pg_query_params` over `pg_query` is that parameter values may be separated from the `query` string, thus avoiding the need for tedious and error-prone quoting and escaping. Unlike `pg_query`, `pg_query_params` allows at most one SQL command in the given string. (There can be semicolons in it, but not more than one nonempty command.)

# Parameters

`connection`  

`query`  
The parameterized SQL statement. Must contain only a single statement. (multiple statements separated by semi-colons are not allowed.) If any parameters are used, they are referred to as \$1, \$2, etc.

User-supplied values should always be passed as parameters, not interpolated into the query string, where they form possible [ SQL injection](#security.database.sql-injection) attack vectors and introduce bugs when handling data containing quotes. If for some reason you cannot use a parameter, ensure that interpolated values are [properly escaped](#function.pg-escape-string).

`params`  
An array of parameter values to substitute for the \$1, \$2, etc. placeholders in the original prepared query string. The number of elements in the array must match the number of placeholders.

Values intended for `bytea` fields are not supported as parameters. Use `pg_escape_bytea` instead, or use the large object functions.

# Return Values

An `PgSql\Result` instance on success, .

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

Using `pg_query_params`

</div>

```
<?php
// Connect to a database named "mary"
$dbconn = pg_connect("dbname=mary");

// Find all shops named Joe's Widgets.  Note that it is not necessary to
// escape "Joe's Widgets"
$result = pg_query_params($dbconn, 'SELECT * FROM shops WHERE name = $1', array("Joe's Widgets"));

// Compare against just using pg_query
$str = pg_escape_string("Joe's Widgets");
$result = pg_query($dbconn, "SELECT * FROM shops WHERE name = '{$str}'");

?>

    
```

</div>

# See Also

`pg_query`
