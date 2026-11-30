<!-- Source: PHP Documentation, php/doc-en, reference/sqlsrv/functions/sqlsrv-num-fields.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

sqlsrv_num_fields

Retrieves the number of fields (columns) on a statement

# Description

    mixed sqlsrv_num_fields(resource $stmt)

Retrieves the number of fields (columns) on a statement.

# Parameters

`stmt`  
The statement for which the number of fields is returned. `sqlsrv_num_fields` can be called on a statement before or after statement execution.

# Return Values

Returns the number of fields on success. Returns `false` otherwise.

# Examples

<div class="example">

<div class="title">

`sqlsrv_num_fields` example

</div>

```
<?php
$serverName = "serverName\sqlexpress";
$connectionInfo = array( "Database"=>"dbName", "UID"=>"username", "PWD"=>"password");
$conn = sqlsrv_connect( $serverName, $connectionInfo);
if( $conn === false ) {
   die( print_r( sqlsrv_errors(), true));
}

$sql = "SELECT * FROM Table_1";
$stmt = sqlsrv_query($conn, $sql);
if( $stmt === false) {
   die( print_r( sqlsrv_errors(), true));
}

$numFields = sqlsrv_num_fields( $stmt );

while( sqlsrv_fetch( $stmt )) {
   // Iterate through the fields of each row.
   for($i = 0; $i < $numFields; $i++) {
      echo sqlsrv_get_field($stmt, $i)." ";
   }
   echo "<br />";
}
?>

   
```

</div>

# See Also

sqlsrv_field_metadata

sqlsrv_fetch

sqlsrv_get_field
