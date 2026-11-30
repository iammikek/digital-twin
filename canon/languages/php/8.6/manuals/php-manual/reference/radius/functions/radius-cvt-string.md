<!-- Source: PHP Documentation, php/doc-en, reference/radius/functions/radius-cvt-string.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

radius_cvt_string

Converts raw data to string

# Description

    string radius_cvt_string(string $data)

Converts raw data to string

# Parameters

`data`  
Input data

# Return Values

Returns the string, retrieved from data.

# Examples

<div class="example">

<div class="title">

`radius_cvt_string` example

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

    switch ($attr) {

    case RADIUS_FILTER_ID:
        $id = radius_cvt_string($data);
        echo "Filter ID: $id<br>\n";
        break;
    }
}
?>

   
```

</div>

# See Also

radius_cvt_addr

radius_cvt_int
