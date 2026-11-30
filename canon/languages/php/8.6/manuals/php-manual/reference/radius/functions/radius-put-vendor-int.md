<!-- Source: PHP Documentation, php/doc-en, reference/radius/functions/radius-put-vendor-int.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

radius_put_vendor_int

Attaches a vendor specific integer attribute

# Description

    bool radius_put_vendor_int(resource $radius_handle, int $vendor, int $type, int $value, [int $options = 0], [int $tag])

Attaches a vendor specific integer attribute to the current RADIUS request.

# Parameters

`value`  
The attribute value.

# Return Values

# Changelog

| Version           | Description                                    |
|-------------------|------------------------------------------------|
| PECL radius 1.3.0 | The `options` and `tag` parameters were added. |

# See Also

radius_put_vendor_string
