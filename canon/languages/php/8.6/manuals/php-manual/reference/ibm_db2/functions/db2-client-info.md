<!-- Source: PHP Documentation, php/doc-en, reference/ibm_db2/functions/db2-client-info.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

db2_client_info

Returns an object with properties that describe the DB2 database client

# Description

    stdClass db2_client_info(resource $connection)

This function returns an object with read-only properties that return information about the DB2 database client. The following table lists the DB2 client properties:

<table>
<caption>DB2 client properties</caption>
<thead>
<tr>
<th>Property name</th>
<th>Return type</th>
<th>Description</th>
</tr>
</thead>
<tbody>
<tr>
<td>APPL_CODEPAGE</td>
<td>int</td>
<td>The application code page.</td>
</tr>
<tr>
<td>CONN_CODEPAGE</td>
<td>int</td>
<td>The code page for the current connection.</td>
</tr>
<tr>
<td>DATA_SOURCE_NAME</td>
<td>string</td>
<td>The data source name (DSN) used to create the current connection to the database.</td>
</tr>
<tr>
<td>DRIVER_NAME</td>
<td>string</td>
<td>The name of the library that implements the DB2 Call Level Interface (CLI) specification.</td>
</tr>
<tr>
<td>DRIVER_ODBC_VER</td>
<td>string</td>
<td>The version of ODBC that the DB2 client supports. This returns a string "MM.mm" where <code>MM</code> is the major version and <code>mm</code> is the minor version. The DB2 client always returns "03.51".</td>
</tr>
<tr>
<td>DRIVER_VER</td>
<td>string</td>
<td>The version of the client, in the form of a string "MM.mm.uuuu" where <code>MM</code> is the major version, <code>mm</code> is the minor version, and <code>uuuu</code> is the update. For example, "08.02.0001" represents major version 8, minor version 2, update 1.</td>
</tr>
<tr>
<td>ODBC_SQL_CONFORMANCE</td>
<td>string</td>
<td><p>The level of ODBC SQL grammar supported by the client:</p>
<dl>
<dt>MINIMUM</dt>
<dd>
<p>Supports the minimum ODBC SQL grammar.</p>
</dd>
<dt>CORE</dt>
<dd>
<p>Supports the core ODBC SQL grammar.</p>
</dd>
<dt>EXTENDED</dt>
<dd>
<p>Supports extended ODBC SQL grammar.</p>
</dd>
</dl></td>
</tr>
<tr>
<td>ODBC_VER</td>
<td>string</td>
<td>The version of ODBC that the ODBC driver manager supports. This returns a string "MM.mm.rrrr" where <code>MM</code> is the major version, <code>mm</code> is the minor version, and <code>rrrr</code> is the release. The DB2 client always returns "03.01.0000".</td>
</tr>
</tbody>
</table>

# Parameters

`connection`  
Specifies an active DB2 client connection.

# Return Values

Returns an object on a successful call,

# Examples

<div class="example">

<div class="title">

A `db2_client_info` example

</div>

To retrieve information about the client, you must pass a valid database connection resource to `db2_client_info`.

```
<?php
$conn = db2_connect( 'SAMPLE', 'db2inst1', 'ibmdb2' );
$client = db2_client_info( $conn );

if ($client) {
    echo "DRIVER_NAME: ";           var_dump( $client->DRIVER_NAME );
    echo "DRIVER_VER: ";            var_dump( $client->DRIVER_VER );
    echo "DATA_SOURCE_NAME: ";      var_dump( $client->DATA_SOURCE_NAME );
    echo "DRIVER_ODBC_VER: ";       var_dump( $client->DRIVER_ODBC_VER );
    echo "ODBC_VER: ";              var_dump( $client->ODBC_VER );
    echo "ODBC_SQL_CONFORMANCE: ";  var_dump( $client->ODBC_SQL_CONFORMANCE );
    echo "APPL_CODEPAGE: ";         var_dump( $client->APPL_CODEPAGE );
    echo "CONN_CODEPAGE: ";         var_dump( $client->CONN_CODEPAGE );
}
else {
    echo "Error retrieving client information.
     Perhaps your database connection was invalid.";
}
db2_close($conn);

?>
   
```

    DRIVER_NAME: string(8) "libdb2.a"
    DRIVER_VER: string(10) "08.02.0001"
    DATA_SOURCE_NAME: string(6) "SAMPLE"
    DRIVER_ODBC_VER: string(5) "03.51"
    ODBC_VER: string(10) "03.01.0000"
    ODBC_SQL_CONFORMANCE: string(8) "EXTENDED"
    APPL_CODEPAGE: int(819)
    CONN_CODEPAGE: int(819)

       

</div>

# See Also

db2_server_info
