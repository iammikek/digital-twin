<!-- Source: PHP Documentation, php/doc-en, reference/cubrid/functions/cubrid-lob-close.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

cubrid_lob_close

Close BLOB/CLOB data

# Description

    bool cubrid_lob_close(array $lob_identifier_array)

`cubrid_lob_close` is used to close all BLOB/CLOB returned from `cubrid_lob_get`.

# Parameters

`lob_identifier_array`  
LOB identifier array returned from `cubrid_lob_get`.

# Return Values

# Examples

<div class="example">

<div class="title">

`cubrid_lob_close` example

</div>

```
<?php
$conn = cubrid_connect ("localhost", 33000, "demodb", "dba");

cubrid_execute($conn,"DROP TABLE if exists doc");
cubrid_execute($conn,"CREATE TABLE doc (id INT, doc_content CLOB)");
cubrid_execute($conn,"INSERT INTO doc VALUES (5,'hello,cubrid')");

$lobs = cubrid_lob_get($conn, "SELECT doc_content FROM doc WHERE id=5");
echo "Doc size: ".cubrid_lob_size($lobs[0])." bytes";
cubrid_lob_export($conn, $lobs[0], "doc_5.txt");
cubrid_lob_close($lobs);
cubrid_disconnect($conn);
?>

   
```

</div>

# See Also

cubrid_lob_get

cubrid_lob_size

cubrid_lob_export

cubrid_lob_send
