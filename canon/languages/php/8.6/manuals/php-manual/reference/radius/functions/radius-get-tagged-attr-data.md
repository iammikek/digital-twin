<!-- Source: PHP Documentation, php/doc-en, reference/radius/functions/radius-get-tagged-attr-data.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

radius_get_tagged_attr_data

Extracts the data from a tagged attribute

# Description

    string radius_get_tagged_attr_data(string $data)

If a tagged attribute has been returned from `radius_get_attr`, `radius_get_tagged_attr_data` will return the data from the attribute.

# Parameters

`data`  
The tagged attribute to be decoded.

# Return Values

Returns the data from the tagged attribute .

# Examples

<div class="example">

<div class="title">

`radius_get_tagged_attr_data` example

</div>

```
<?php
while ($resa = radius_get_attr($res)) {
    if (!is_array($resa)) {
        printf ("Error getting attribute: %s\n",  radius_strerror($res));
        exit;
    }

    $attr = $resa['attr'];
    $data = $resa['data'];

    $tag = radius_get_tagged_attr_tag($data);
    $value = radius_get_tagged_attr_data($data);

    printf("Got tagged attribute with tag %d and value %s\n", $tag, $value);
}
?>

   
```

</div>

# See Also

radius_get_attr

radius_get_tagged_attr_tag
