<!-- Source: PHP Documentation, php/doc-en, reference/cubrid/cubridmysql/cubrid-list-dbs.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

cubrid_list_dbs

Return an array with the list of all existing CUBRID databases

# Description

    array cubrid_list_dbs([resource $conn_identifier])

This function returns an array with the list of all existing Cubrid databases.

# Parameters

`conn_identifier`  
The CUBRID connection.

# Return Values

An numeric array with all existing Cubrid databases; on success.

`false` on failure.

# Examples

<div class="example">

<div class="title">

`cubrid_list_dbs` example

</div>

```
<?php
$conn = cubrid_connect("localhost", 33000, "demodb");

$db_list = cubrid_list_dbs($conn);
var_dump($db_list);

cubrid_disconnect($conn);
?>

   
```

    array(1) {
      [0]=>
      string(6) "demodb"
    }

        

</div>
