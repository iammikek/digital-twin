<!-- Source: PHP Documentation, php/doc-en, reference/cubrid/functions/cubrid-close-request.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

cubrid_close_request

Close the request handle

# Description

    bool cubrid_close_request(resource $req_identifier)

The `cubrid_close_request` function closes the request handle given by the `req_identifier` argument, and releases the memory region related to the handle. It is an alias of `cubrid_close_prepare`.

# Parameters

`req_identifier`  
Request identifier.

# Return Values

Return `true` on success.

# Examples

<div class="example">

<div class="title">

`cubrid_close_request` example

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
      cubrid_close_request($req); // or you can use cubrid_close_prepare($req)
   }
   cubrid_disconnect($con);
}
?>

   
```

</div>

# See Also

cubrid_close_prepare
