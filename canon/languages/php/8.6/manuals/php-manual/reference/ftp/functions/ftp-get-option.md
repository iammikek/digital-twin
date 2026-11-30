<!-- Source: PHP Documentation, php/doc-en, reference/ftp/functions/ftp-get-option.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ftp_get_option

Retrieves various runtime behaviours of the current FTP connection

# Description

    int ftp_get_option(FTP\Connection $ftp, int $option)

This function returns the value for the requested `option` from the specified FTP connection.

# Parameters

`ftp`  

`option`  
Currently, the following options are supported:

|  |  |
|----|----|
| `FTP_TIMEOUT_SEC` | Returns the current timeout used for network related operations. |
| `FTP_AUTOSEEK` | Returns `true` if this option is on, `false` otherwise. |

Supported runtime FTP options

# Return Values

Returns the value of the requested `option`.

# Errors/Exceptions

Throws a ValueError if `option` is not `FTP_TIMEOUT_SEC`, `FTP_AUTOSEEK`, or `FTP_USEPASVADDRESS`.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | A ValueError is now thrown if `option` is not supported; previously, an `E_WARNING` was emitted and `false` was returned. |

# Examples

<div class="example">

<div class="title">

`ftp_get_option` example

</div>

```
<?php
// Get the timeout of the given FTP connection
$timeout = ftp_get_option($ftp, FTP_TIMEOUT_SEC);
?>

    
```

</div>

# See Also

`ftp_set_option`
