<!-- Source: PHP Documentation, php/doc-en, reference/ftp/functions/ftp-connect.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ftp_connect

Opens an FTP connection

# Description

    FTP\Connection ftp_connect(string $hostname, [int $port = 21], [int $timeout = 90])

`ftp_connect` opens an FTP connection to the specified `hostname`.

# Parameters

`hostname`  
The FTP server address. This parameter shouldn't have any trailing slashes and shouldn't be prefixed with `ftp://`.

`port`  
This parameter specifies an alternate port to connect to. If it is omitted or set to zero, then the default FTP port, 21, will be used.

`timeout`  
This parameter specifies the timeout in seconds for all subsequent network operations. If omitted, the default value is 90 seconds. The timeout can be changed and queried at any time with `ftp_set_option` and `ftp_get_option`.

# Return Values

Returns an `FTP\Connection` instance on success,.

# Errors/Exceptions

Throws a ValueError if `timeout` is less than or equal to `0`.

# Changelog

| Version | Description |
|----|----|
| 8.1.0 | Returns an `FTP\Connection` instance now; previously, a `resource` was returned. |
| 8.0.0 | A ValueError is now thrown if `timeout` is less than or equal to `0`; previously, an `E_WARNING` was emitted and `false` was returned. |

# Examples

<div class="example">

<div class="title">

`ftp_connect` example

</div>

```
<?php

$ftp_server = "ftp.example.com";

// set up a connection or die
$ftp = ftp_connect($ftp_server) or die("Couldn't connect to $ftp_server"); 

?>
  
    
```

</div>

# See Also

`ftp_close`, `ftp_ssl_connect`
