<!-- Source: PHP Documentation, php/doc-en, reference/radius/functions/radius-put-int.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

radius_put_int

Attaches an integer attribute

# Description

    bool radius_put_int(resource $radius_handle, int $type, int $value, [int $options = 0], [int $tag])

Attaches an integer attribute to the current RADIUS request.

# Parameters

`value`  
The attribute value.

# Return Values

# Changelog

| Version           | Description                                    |
|-------------------|------------------------------------------------|
| PECL radius 1.3.0 | The `options` and `tag` parameters were added. |

# Examples

<div class="example">

<div class="title">

`radius_put_int` example

</div>

```
<?php
if (!radius_put_int($res, RAD_FRAMED_PROTOCOL, RAD_PPP)) {
   echo 'RadiusError:' . radius_strerror($res). "\n<br />";
   exit;
}
?>

   
```

</div>

# See Also

radius_put_string

radius_put_vendor_int

radius_put_vendor_string
