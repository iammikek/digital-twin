<!-- Source: PHP Documentation, php/doc-en, reference/radius/functions/radius-cvt-int.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

radius_cvt_int

Converts raw data to integer

# Description

    int radius_cvt_int(string $data)

Converts raw data to integer

# Parameters

`data`  
Input data

# Return Values

Returns the integer, retrieved from data.

# Examples

<div class="example">

<div class="title">

`radius_cvt_int` example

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

    case RADIUS_FRAMED_MTU:
        $mtu = radius_cvt_int($data);
        echo "MTU: $mtu<br>\n";
        break;
    }
}
?>

   
```

</div>

# See Also

radius_cvt_addr

radius_cvt_string
