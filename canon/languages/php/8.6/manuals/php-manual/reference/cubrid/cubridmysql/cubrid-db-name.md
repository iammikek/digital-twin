<!-- Source: PHP Documentation, php/doc-en, reference/cubrid/cubridmysql/cubrid-db-name.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

cubrid_db_name

Get db name from results of cubrid_list_dbs

# Description

    string cubrid_db_name(array $result, int $index)

Retrieve the database name from a call to `cubrid_list_dbs`.

# Parameters

`result`  
The result pointer from a call to `cubrid_list_dbs`.

`index`  
The index into the result set.

# Return Values

Returns the database name on success, and `false` on failure. If `false` is returned, use `cubrid_error` to determine the nature of the error.

# Examples

<div class="example">

<div class="title">

`cubrid_db_name` example

</div>

```
<?php
error_reporting(E_ALL);

$conn = cubrid_connect('localhost', 33000, 'demodb', 'dba', '');
$db_list = cubrid_list_dbs($conn);

$i = 0;
$cnt = count($db_list);
while ($i < $cnt) {
    echo cubrid_db_name($db_list, $i) . "\n";
    $i++;
}
?>

   
```

    demodb

        

</div>

# See Also

cubrid_list_dbs
