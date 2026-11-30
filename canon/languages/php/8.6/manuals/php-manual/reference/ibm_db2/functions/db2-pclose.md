<!-- Source: PHP Documentation, php/doc-en, reference/ibm_db2/functions/db2-pclose.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

db2_pclose

Closes a persistent database connection

# Description

    bool db2_pclose(resource $connection)

This function closes a DB2 client connection created with `db2_pconnect` and returns the corresponding resources to the database server.

> [!NOTE]
> This function is only available on i5/OS in response to i5/OS system administration requests.

If you have a persistent DB2 client connection created with `db2_pconnect`, you may use this function to close the connection. To avoid substantial connection performance penalties, this function should only be used in rare cases when the persistent connection has become unresponsive or the persistent connection will not be needed for a long period of time.

# Parameters

`connection`  
Specifies an active DB2 client connection.

# Return Values

# Examples

<div id="db2-pclose.example.basic" class="example">

<div class="title">

Closing a persistent connection

</div>

The following example demonstrates a successful attempt to close a connection to an IBM DB2 i5/OS database.

```
<?php
$conn = db2_pconnect('', '', '');
$rc = db2_pclose($conn);
if ($rc) {
    echo "Connection was successfully closed.";
}
?>


   
```

    Connection was successfully closed.

       

</div>

# See Also

db2_close

db2_pconnect
