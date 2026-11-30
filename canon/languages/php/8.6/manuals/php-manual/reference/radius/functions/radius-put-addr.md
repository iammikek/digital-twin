<!-- Source: PHP Documentation, php/doc-en, reference/radius/functions/radius-put-addr.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

radius_put_addr

Attaches an IP address attribute

# Description

    bool radius_put_addr(resource $radius_handle, int $type, string $addr, [int $options = 0], [int $tag])

Attaches an IP address attribute to the current RADIUS request.

# Parameters

`addr`  
An IPv4 address in string form, such as `10.0.0.1`.

# Return Values

# Changelog

| Version           | Description                                    |
|-------------------|------------------------------------------------|
| PECL radius 1.3.0 | The `options` and `tag` parameters were added. |
