<!-- Source: PHP Documentation, php/doc-en, reference/radius/functions/radius-put-string.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

radius_put_string

Attaches a string attribute

# Description

    bool radius_put_string(resource $radius_handle, int $type, string $value, [int $options = 0], [int $tag])

Attaches a string attribute to the current RADIUS request. In general, `radius_put_attr` is a more useful function for attaching string attributes, as it is binary safe.

# Parameters

`value`  
The attribute value. This value is expected by the underlying library to be null terminated, therefore this parameter is not binary safe.

# Return Values

# Changelog

| Version           | Description                                    |
|-------------------|------------------------------------------------|
| PECL radius 1.3.0 | The `options` and `tag` parameters were added. |

# Examples

<div class="example">

<div class="title">

`radius_put_string` example

</div>

```
<?php
if (!radius_put_string($res, RADIUS_USER_NAME, 'billy')) {
    echo 'RadiusError:' . radius_strerror($res). "\n<br />";
    exit;
}
?>

   
```

</div>

# See Also

radius_put_int

radius_put_vendor_int

radius_put_vendor_string
