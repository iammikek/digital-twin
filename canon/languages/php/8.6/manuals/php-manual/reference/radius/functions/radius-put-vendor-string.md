<!-- Source: PHP Documentation, php/doc-en, reference/radius/functions/radius-put-vendor-string.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

radius_put_vendor_string

Attaches a vendor specific string attribute

# Description

    bool radius_put_vendor_string(resource $radius_handle, int $vendor, int $type, string $value, [int $options = 0], [int $tag])

Attaches a vendor specific string attribute to the current RADIUS request. In general, `radius_put_vendor_attr` is a more useful function for attaching string attributes, as it is binary safe.

# Parameters

`value`  
The attribute value. This value is expected by the underlying library to be null terminated, therefore this parameter is not binary safe.

# Return Values

# Changelog

| Version           | Description                                    |
|-------------------|------------------------------------------------|
| PECL radius 1.3.0 | The `options` and `tag` parameters were added. |

# See Also

radius_put_vendor_int
