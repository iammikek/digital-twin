<!-- Source: PHP Documentation, php/doc-en, reference/pgsql/functions/pg-execute.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pg_execute

Sends a request to execute a prepared statement with given parameters, and waits for the result

# Description

    PgSql\Result pg_execute([PgSql\Connection $connection], string $statement_name, array $params)

Sends a request to execute a prepared statement with given parameters, and waits for the result.

`pg_execute` is like `pg_query_params`, but the command to be executed is specified by naming a previously-prepared statement, instead of giving a query string. This feature allows commands that will be used repeatedly to be parsed and planned just once, rather than each time they are executed. The statement must have been prepared previously in the current session.

The parameters are identical to `pg_query_params`, except that the name of a prepared statement is given instead of a query string.

# Parameters

`connection`  

`statement_name`  
The name of the prepared statement to execute. if "" is specified, then the unnamed statement is executed. The name must have been previously prepared using `pg_prepare`, `pg_send_prepare` or a `PREPARE` SQL command.

`params`  
An array of parameter values to substitute for the \$1, \$2, etc. placeholders in the original prepared query string. The number of elements in the array must match the number of placeholders.

> [!WARNING]
> Elements are converted to strings by calling this function.

# Return Values

An `PgSql\Result` instance on success, .

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

Using `pg_execute`

</div>

```
<?php
// Connect to a database named "mary"
$dbconn = pg_connect("dbname=mary");

// Prepare a query for execution
$result = pg_prepare($dbconn, "my_query", 'SELECT * FROM shops WHERE name = $1');

// Execute the prepared query.  Note that it is not necessary to escape
// the string "Joe's Widgets" in any way
$result = pg_execute($dbconn, "my_query", array("Joe's Widgets"));

// Execute the same prepared query, this time with a different parameter
$result = pg_execute($dbconn, "my_query", array("Clothes Clothes Clothes"));

?>

    
```

</div>

# See Also

`pg_prepare`, `pg_send_prepare`, `pg_query_params`
