<!-- Source: PHP Documentation, php/doc-en, reference/ftp/functions/ftp-close.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ftp_close

Closes an FTP connection

# Description

    bool ftp_close(FTP\Connection $ftp)

`ftp_close` closes the given link identifier and releases the `resource`.

> [!NOTE]
> After calling this function, you can no longer use the FTP connection and must create a new one with `ftp_connect`.

# Parameters

`ftp`  

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`ftp_close` example

</div>

```
<?php

// set up basic connection
$ftp = ftp_connect($ftp_server);

// login with username and password
$login_result = ftp_login($ftp, $ftp_user_name, $ftp_user_pass);

// print the current directory
echo ftp_pwd($ftp);

// close this connection
ftp_close($ftp);
?>

    
```

</div>

# See Also

`ftp_connect`
