<!-- Source: PHP Documentation, php/doc-en, reference/cubrid/functions/cubrid-lob-size.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

cubrid_lob_size

Get BLOB/CLOB data size

# Description

    string cubrid_lob_size(resource $lob_identifier)

`cubrid_lob_size` is used to get BLOB/CLOB data size.

# Parameters

`lob_identifier`  
LOB identifier.

# Return Values

A string representing LOB data size, when process is successful,.

# Changelog

| Version | Description                                  |
|---------|----------------------------------------------|
| 8.4.0   | Change return value type from int to string. |

# Examples

<div class="example">

<div class="title">

`cubrid_lob_size` example

</div>

```
<?php
$lobs = cubrid_lob_get($con, "SELECT doc_content FROM doc WHERE doc_id=5");
echo "Doc size:".cubrid_lob_size($lobs[0]);
cubrid_lob_export($conn, $lobs[0], "doc_5.txt");
cubrid_lob_close($lobs);
?>

   
```

</div>

# See Also

cubrid_lob_get

cubrid_lob_close

cubrid_lob_export

cubrid_lob_send
