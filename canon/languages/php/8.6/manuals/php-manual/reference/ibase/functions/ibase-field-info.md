<!-- Source: PHP Documentation, php/doc-en, reference/ibase/functions/ibase-field-info.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ibase_field_info

Get information about a field

# Description

    array ibase_field_info(resource $result, int $field_number)

Returns an array with information about a field after a select query has been run.

# Parameters

`result`  
An InterBase result identifier.

`field_number`  
Field offset.

# Return Values

Returns an array with the following keys: `name`, `alias`, `relation`, `length` and `type`.

# Examples

<div class="example">

<div class="title">

`ibase_field_info` example

</div>

```
<?php
$rs = ibase_query("SELECT * FROM tablename");
$coln = ibase_num_fields($rs);
for ($i = 0; $i < $coln; $i++) {
    $col_info = ibase_field_info($rs, $i);
    echo "name: ". $col_info['name']. "\n";
    echo "alias: ". $col_info['alias']. "\n";
    echo "relation: ". $col_info['relation']. "\n";
    echo "length: ". $col_info['length']. "\n";
    echo "type: ". $col_info['type']. "\n";
}
?>

   
```

</div>

# See Also

ibase_num_fields
