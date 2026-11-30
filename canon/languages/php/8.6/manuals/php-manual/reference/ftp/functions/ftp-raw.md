<!-- Source: PHP Documentation, php/doc-en, reference/ftp/functions/ftp-raw.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ftp_raw

Sends an arbitrary command to an FTP server

# Description

    array ftp_raw(FTP\Connection $ftp, string $command)

Sends an arbitrary `command` to the FTP server.

# Parameters

`ftp`  

`command`  
The command to execute.

# Return Values

Returns the server's response as an array of strings, or `null` on failure. No parsing is performed on the response string, nor does `ftp_raw` determine if the command succeeded.

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

Using `ftp_raw` to login to an FTP server manually.

</div>

```
<?php
$ftp = ftp_connect("ftp.example.com");

/* This is the same as: 
   ftp_login($ftp, "joeblow", "secret"); */
ftp_raw($ftp, "USER joeblow");
ftp_raw($ftp, "PASS secret");
?>

    
```

</div>

# See Also

`ftp_exec`
