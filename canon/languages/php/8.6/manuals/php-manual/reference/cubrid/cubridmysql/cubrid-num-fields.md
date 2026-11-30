<!-- Source: PHP Documentation, php/doc-en, reference/cubrid/cubridmysql/cubrid-num-fields.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

cubrid_num_fields

Return the number of columns in the result set

# Description

    int cubrid_num_fields(resource $result)

This function returns the number of columns in the result set, on success, or it returns FALSE on failure.

# Parameters

`result`  
`result` comes from a call to `cubrid_execute`, `cubrid_query` and `cubrid_prepare`

# Return Values

Number of columns, on success.

-1 if SQL sentence is not SELECT.

`false` when process is unsuccessful.

# Examples

<div class="example">

<div class="title">

`cubrid_num_fields` example

</div>

```
<?php
$conn = cubrid_connect("localhost", 33000, "demodb");

$req = cubrid_execute($conn, "SELECT * FROM code");

$row_num = cubrid_num_rows($req);
$col_num = cubrid_num_fields($req);

printf("Row Num: %d\nColumn Num: %d\n", $row_num, $col_num);

cubrid_disconnect($conn);
?>

   
```

    Row Num: 6
    Column Num: 2

        

</div>
