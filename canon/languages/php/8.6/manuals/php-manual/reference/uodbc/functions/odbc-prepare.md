<!-- Source: PHP Documentation, php/doc-en, reference/uodbc/functions/odbc-prepare.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

odbc_prepare

Prepares a statement for execution

# Description

    Odbc\Result odbc_prepare(Odbc\Connection $odbc, string $query)

Prepares a statement for execution. can be used later to execute the statement with `odbc_execute`.

Some databases (such as IBM DB2, MS SQL Server, and Oracle) support stored procedures that accept parameters of type IN, INOUT, and OUT as defined by the ODBC specification. However, the Unified ODBC driver currently only supports parameters of type IN to stored procedures.

# Parameters

`odbc`  

`query`  
The query string statement being prepared.

# Return Values

if the SQL command was prepared successfully. Returns `false` on error.

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`odbc_execute` and `odbc_prepare` example

</div>

In the following code, `$success` will only be `true` if all three parameters to myproc are IN parameters:

```
<?php
$a = 1;
$b = 2;
$c = 3;
$stmt    = odbc_prepare($conn, 'CALL myproc(?,?,?)');
$success = odbc_execute($stmt, array($a, $b, $c));
?>

    
```

</div>

If you need to call a stored procedure using INOUT or OUT parameters, the recommended workaround is to use a native extension for your database (for example, [oci8](#ref.oci8) for Oracle).

# See Also

`odbc_execute`
