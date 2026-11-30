<!-- Source: PHP Documentation, php/doc-en, reference/sqlsrv/functions/sqlsrv-close.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

sqlsrv_close

Closes an open connection and releases resources associated with the connection

# Description

    bool sqlsrv_close(resource $conn)

Closes an open connection and releases resources associated with the connection.

# Parameters

`conn`  
The connection to be closed.

# Return Values

# Examples

<div class="example">

<div class="title">

`sqlsrv_close` example

</div>

```
<?php
$serverName = "serverName\sqlexpres";
$connOptions = array("UID"=>"username", "PWD"=>"password", "Database"=>"dbname");
$conn = sqlsrv_connect( $serverName, $connOptions );
if( $conn === false ) {
     die( print_r( sqlsrv_errors(), true));
}

//-------------------------------------
// Perform database operations here.
//-------------------------------------

// Close the connection.
sqlsrv_close( $conn );
?>

   
```

</div>

# See Also

sqlsrv_connect
