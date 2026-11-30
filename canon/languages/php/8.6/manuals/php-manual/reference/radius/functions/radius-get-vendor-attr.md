<!-- Source: PHP Documentation, php/doc-en, reference/radius/functions/radius-get-vendor-attr.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

radius_get_vendor_attr

Extracts a vendor specific attribute

# Description

    array radius_get_vendor_attr(string $data)

If `radius_get_attr` returns `RADIUS_VENDOR_SPECIFIC`, `radius_get_vendor_attr` may be called to determine the vendor.

# Parameters

`data`  
Input data

# Return Values

Returns an associative array containing the attribute-type, vendor and the data, or `false` on error.

# Examples

<div class="example">

<div class="title">

`radius_get_vendor_attr` example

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
    printf("Got Attr:%d %d Bytes %s\n", $attr, strlen($data), bin2hex($data));
    if ($attr == RADIUS_VENDOR_SPECIFIC) {

        $resv = radius_get_vendor_attr($data);
        if (is_array($resv)) {
            $vendor = $resv['vendor'];
            $attrv = $resv['attr'];
            $datav = $resv['data'];
            printf("Got Vendor Attr:%d %d Bytes %s\n", $attrv, strlen($datav), bin2hex($datav));
        }

    }
}
?>

   
```

</div>

# See Also

radius_get_attr

radius_put_vendor_attr
