<!-- Source: PHP Documentation, php/doc-en, reference/ibase/functions/ibase-num-fields.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ibase_num_fields

Get the number of fields in a result set

# Description

    int ibase_num_fields(resource $result_id)

Get the number of fields in a result set.

# Parameters

`result_id`  
An InterBase result identifier.

# Return Values

Returns the number of fields as an integer.

# Examples

<div class="example">

<div class="title">

`ibase_num_fields` example

</div>

```
<?php
$rs = ibase_query("SELECT * FROM tablename");
$coln = ibase_num_fields($rs);
for ($i = 0; $i < $coln; $i++) {
    $col_info = ibase_field_info($rs, $i);
    echo "name: " . $col_info['name'] . "\n";
    echo "alias: " . $col_info['alias'] . "\n";
    echo "relation: " . $col_info['relation'] . "\n";
    echo "length: " . $col_info['length'] . "\n";
    echo "type: " . $col_info['type'] . "\n";
}
?>

   
```

</div>

# See Also

ibase_field_info
