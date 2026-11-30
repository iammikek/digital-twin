<!-- Source: PHP Documentation, php/doc-en, reference/cubrid/oldaliases/cubrid-send-glo.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

cubrid_send_glo

Read data from glo and send it to std output

# Description

    int cubrid_send_glo(resource $conn_identifier, string $oid)

The `cubrid_send_glo` function is used to read data from glo instance and sends it to the PHP standard output.

# Parameters

`conn_identifier`  
Connection identifier.

`oid`  
Oid of the glo instance that you want to read data from.

# Return Values

`true`, when process is successful.

`false`, when process is unsuccessful.

# Examples

<div class="example">

<div class="title">

`cubrid_send_glo` example

</div>

```
<?php
$req = cubrid_execute ($con, "select image from person where id =1");
if ($req) {
  list ($oid) = cubrid_fetch($req);
  cubrid_close_request($req);
  Header ("Content-type: image/jpeg");
  cubrid_send_glo ($con, $oid);
}
?>

   
```

</div>

# Notes

> [!NOTE]
> `cubrid_send_glo`

> [!NOTE]
> This function is removed from CUBRID 3.1.

# See Also

cubrid_new_glo

cubrid_save_to_glo

cubrid_load_from_glo
