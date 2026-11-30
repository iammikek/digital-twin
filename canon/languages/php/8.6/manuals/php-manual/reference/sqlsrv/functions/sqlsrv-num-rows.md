<!-- Source: PHP Documentation, php/doc-en, reference/sqlsrv/functions/sqlsrv-num-rows.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

sqlsrv_num_rows

Retrieves the number of rows in a result set

# Description

    mixed sqlsrv_num_rows(resource $stmt)

Retrieves the number of rows in a result set. This function requires that the statement resource be created with a static or keyset cursor. For more information, see `sqlsrv_query`, `sqlsrv_prepare`, or [Specifying a Cursor Type and Selecting Rows](https://msdn.microsoft.com/en-us/library/ee376927.aspx) in the Microsoft SQLSRV documentation.

# Parameters

`stmt`  
The statement for which the row count is returned. The statement resource must be created with a static or keyset cursor. For more information, see `sqlsrv_query`, `sqlsrv_prepare`, or [Specifying a Cursor Type and Selecting Rows](https://msdn.microsoft.com/en-us/library/ee376927.aspx) in the Microsoft SQLSRV documentation.

# Return Values

Returns the number of rows retrieved on success and `false` if an error occurred. If a forward cursor (the default) or dynamic cursor is used, `false` is returned.

# Examples

<div class="example">

<div class="title">

`sqlsrv_num_rows` example

</div>

```
<?php
$server = "serverName\sqlexpress";
$connectionInfo = array( "Database"=>"dbName", "UID"=>"username", "PWD"=>"password" );
$conn = sqlsrv_connect( $server, $connectionInfo );

$sql = "SELECT * FROM Table_1";
$params = array();
$options =  array( "Scrollable" => SQLSRV_CURSOR_KEYSET );
$stmt = sqlsrv_query( $conn, $sql , $params, $options );

$row_count = sqlsrv_num_rows( $stmt );

if ($row_count === false)
   echo "Error in retrieving row count.";
else
   echo $row_count;
?>

   
```

</div>

# See Also

sqlsrv_has_rows

sqlsrv_rows_affected
