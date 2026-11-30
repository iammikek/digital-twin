<!-- Source: PHP Documentation, php/doc-en, reference/sqlsrv/functions/sqlsrv-has-rows.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

sqlsrv_has_rows

Indicates whether the specified statement has rows

# Description

    bool sqlsrv_has_rows(resource $stmt)

Indicates whether the specified statement has rows.

# Parameters

`stmt`  
A statement resource returned by `sqlsrv_query` or `sqlsrv_execute`.

# Return Values

Returns `true` if the specified statement has rows and `false` if the statement does not have rows or if an error occurred.

# Examples

<div class="example">

<div class="title">

`sqlsrv_has_rows` example

</div>

```
<?php
$server = "serverName\sqlexpress";
$connectionInfo = array( "Database"=>"dbName", "UID"=>"username", "PWD"=>"password" );
$conn = sqlsrv_connect( $server, $connectionInfo );

$stmt = sqlsrv_query( $conn, "SELECT * FROM Table_1");

if ($stmt) {
   $rows = sqlsrv_has_rows( $stmt );
   if ($rows === true)
      echo "There are rows. <br />";
   else
      echo "There are no rows. <br />";
}
?>

   
```

</div>

# See Also

sqlsrv_num_rows

sqlsrv_query
