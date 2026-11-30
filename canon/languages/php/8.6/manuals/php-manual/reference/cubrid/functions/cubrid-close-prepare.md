<!-- Source: PHP Documentation, php/doc-en, reference/cubrid/functions/cubrid-close-prepare.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

cubrid_close_prepare

Close the request handle

# Description

    bool cubrid_close_prepare(resource $req_identifier)

The `cubrid_close_prepare` function closes the request handle given by the `req_identifier` argument, and releases the memory region related to the handle. It is an alias of `cubrid_close_request`.

# Parameters

`req_identifier`  
Request identifier.

# Return Values

Return `true` on success.

# Examples

<div class="example">

<div class="title">

`cubrid_close_prepare` example

</div>

```
<?php
$con = cubrid_connect ("localhost", 33000, "demodb", "dba", "");
if ($con) {
   echo "connected successfully";
   $req = cubrid_execute ( $con, "select * from members",
                           CUBRID_INCLUDE_OID | CUBRID_ASYNC);
   if ($req) {
      while ( list ($id, $name) = cubrid_fetch ($req) ){
         echo $id;
         echo $name;
      }
      cubrid_close_prepare($req); // or you can use cubrid_close_request($req)
   }
   cubrid_disconnect($con);
}
?>

   
```

</div>

# See Also

cubrid_close_request
