<!-- Source: PHP Documentation, php/doc-en, reference/radius/functions/radius-put-vendor-attr.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

radius_put_vendor_attr

Attaches a vendor specific binary attribute

# Description

    bool radius_put_vendor_attr(resource $radius_handle, int $vendor, int $type, string $value, [int $options = 0], [int $tag])

Attaches a vendor specific binary attribute to the current RADIUS request.

# Parameters

`value`  
The attribute value, which will be treated as a raw binary string.

# Return Values

# Changelog

| Version           | Description                                    |
|-------------------|------------------------------------------------|
| PECL radius 1.3.0 | The `options` and `tag` parameters were added. |

# Examples

<div class="example">

<div class="title">

`radius_put_vendor_attr` example

</div>

```
<?php
if (!radius_put_vendor_attr($res, RADIUS_VENDOR_MICROSOFT, RAD_MICROSOFT_MS_CHAP_CHALLENGE, $challenge)) {
    echo 'RadiusError:' . radius_strerror($res). "\n<br />";
    exit;
}
?>

   
```

</div>

# See Also

radius_get_vendor_attr
