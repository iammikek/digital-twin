<!-- Source: PHP Documentation, php/doc-en, reference/sqlsrv/functions/sqlsrv-client-info.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

sqlsrv_client_info

Returns information about the client and specified connection

# Description

    array sqlsrv_client_info(resource $conn)

Returns information about the client and specified connection

# Parameters

`conn`  
The connection about which information is returned.

# Return Values

Returns an associative array with keys described in the table below. Returns `false` otherwise.

| Key           | Description                                     |
|---------------|-------------------------------------------------|
| DriverDllName | SQLNCLI10.DLL                                   |
| DriverODBCVer | ODBC version (xx.yy)                            |
| DriverVer     | SQL Server Native Client DLL version (10.5.xxx) |
| ExtensionVer  | php_sqlsrv.dll version (2.0.xxx.x)              |

Array returned by sqlsrv_client_info

# Examples

<div class="example">

<div class="title">

`sqlsrv_client_info` example

</div>

```
<?php
$serverName = "serverName\sqlexpress";
$connOptions = array("UID"=>"username", "PWD"=>"password");
$conn = sqlsrv_connect( $serverName, $connOptions );

if( $conn === false ) {
    die( print_r( sqlsrv_errors(), true));
}

if( $client_info = sqlsrv_client_info( $conn)) {
    foreach( $client_info as $key => $value) {
        echo $key.": ".$value."<br />";
    }
} else {
    echo "Error in retrieving client info.<br />";
}
?>

   
```

</div>

# See Also

sqlsrv_server_info
