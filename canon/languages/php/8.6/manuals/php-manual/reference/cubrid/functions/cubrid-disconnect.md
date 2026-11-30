<!-- Source: PHP Documentation, php/doc-en, reference/cubrid/functions/cubrid-disconnect.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

cubrid_disconnect

Close a database connection

# Description

    bool cubrid_disconnect([resource $conn_identifier])

The `cubrid_disconnect` function closes the connection handle and disconnects from server. If any request handle is not closed at this point, it will be closed. It is similar to the CUBRID MySQL compatible function `cubrid_close`.

# Parameters

`conn_identifier`  
Connection identifier.

# Return Values

# Examples

<div class="example">

<div class="title">

`cubrid_disconnect` example

</div>

```
<?php
$con = cubrid_connect ("localhost", 33000, "demodb");
if ($con) {
   echo "connected successfully";

   $req = cubrid_execute( $con, "create table person(id int,name char(10))");
   if ($req) {
      cubrid_close_request($req);
      cubrid_commit($con);
   } else {
      cubrid_rollback($con);
   }

   $req = cubrid_execute( $con, "insert into person values(1,'James')");
   if ($req) {
      cubrid_close_request($req);
      cubrid_commit($con);
   } else {
      cubrid_rollback($con);
   }
   cubrid_disconnect($con);
}
?>

   
```

</div>

# See Also

cubrid_close

cubrid_connect

cubrid_connect_with_url
