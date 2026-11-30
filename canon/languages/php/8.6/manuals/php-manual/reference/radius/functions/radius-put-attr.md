<!-- Source: PHP Documentation, php/doc-en, reference/radius/functions/radius-put-attr.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

radius_put_attr

Attaches a binary attribute

# Description

    bool radius_put_attr(resource $radius_handle, int $type, string $value, [int $options = 0], [int $tag])

Attaches a binary attribute to the current RADIUS request.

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

`radius_put_attr` example

</div>

```
    
<?php
mt_srand(time());
$chall = mt_rand();
$chapval = hash('md5', pack('Ca*',1 , 'sepp' . $chall));
$pass = pack('CH*', 1, $chapval);
if (!radius_put_attr($res, RADIUS_CHAP_PASSWORD, $pass)) {
    echo 'RadiusError:' . radius_strerror($res). "\n<br />";
    exit;
}
?>

   
```

</div>

# See Also

radius_get_attr

radius_get_vendor_attr

radius_put_vendor_attr
