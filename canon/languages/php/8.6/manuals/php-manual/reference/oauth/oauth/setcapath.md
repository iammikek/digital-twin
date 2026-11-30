<!-- Source: PHP Documentation, php/doc-en, reference/oauth/oauth/setcapath.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

OAuth::setCAPath

Set CA path and info

# Description

    mixed OAuth::setCAPath([string $ca_path], [string $ca_info])

Sets the Certificate Authority (CA), both for path and info.

# Parameters

`ca_path`  
The CA Path being set.

`ca_info`  
The CA Info being set.

# Return Values

Returns `true` on success, or `false` if either `ca_path` or `ca_info` are considered invalid.

# Changelog

| Version          | Description |
|------------------|-------------|
| PECL oauth 1.0.0 |             |

# See Also

OAuth::getCaPath
