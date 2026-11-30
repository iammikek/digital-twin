<!-- Source: PHP Documentation, php/doc-en, reference/sqlsrv/functions/sqlsrv-server-info.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

sqlsrv_server_info

Returns information about the server

# Description

    array sqlsrv_server_info(resource $conn)

Returns information about the server.

# Parameters

`conn`  
The connection resource that connects the client and the server.

# Return Values

Returns an array as described in the following table:

| CurrentDatabase  | The connected-to database. |
|------------------|----------------------------|
| SQLServerVersion | The SQL Server version.    |
| SQLServerName    | The name of the server.    |

Returned Array

# Examples

<div class="example">

<div class="title">

`sqlsrv_server_info` example

</div>

```
<?php
$serverName = "serverName\sqlexpress";
$conn = sqlsrv_connect( $serverName);
if( $conn === false ) {
     die( print_r( sqlsrv_errors(), true));
}

$server_info = sqlsrv_server_info( $conn);
if( $server_info )
{
    foreach( $server_info as $key => $value) {
       echo $key.": ".$value."<br />";
    }
} else {
      die( print_r( sqlsrv_errors(), true));
}
?>

   
```

</div>

# See Also

sqlsrv_client_info
