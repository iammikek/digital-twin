<!-- Source: PHP Documentation, php/doc-en, reference/ibm_db2/functions/db2-close.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

db2_close

Closes a database connection

# Description

    bool db2_close(resource $connection)

This function closes a DB2 client connection created with `db2_connect` and returns the corresponding resources to the database server.

If you attempt to close a persistent DB2 client connection created with `db2_pconnect`, the close request is ignored and the persistent DB2 client connection remains available for the next caller.

# Parameters

`connection`  
Specifies an active DB2 client connection.

# Return Values

# Examples

<div class="example">

<div class="title">

Closing a connection

</div>

The following example demonstrates a successful attempt to close a connection to an IBM DB2, Cloudscape, or Apache Derby database.

```
<?php
$conn = db2_connect('SAMPLE', 'db2inst1', 'ibmdb2');
$rc = db2_close($conn);
if ($rc) {
    echo "Connection was successfully closed.";
}
?>

   
```

    Connection was successfully closed.

       

</div>

# See Also

db2_connect

db2_pclose

db2_pconnect
