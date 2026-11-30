<!-- Source: PHP Documentation, php/doc-en, reference/ftp/functions/ftp-systype.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ftp_systype

Returns the system type identifier of the remote FTP server

# Description

    string ftp_systype(FTP\Connection $ftp)

Returns the system type identifier of the remote FTP server.

# Parameters

`ftp`  

# Return Values

Returns the remote system type, or `false` on error.

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`ftp_systype` example

</div>

```
<?php

// ftp connection
$ftp = ftp_connect('ftp.example.com');
ftp_login($ftp, 'user', 'password');

// get the system type
if ($type = ftp_systype($ftp)) {
    echo "Example.com is powered by $type\n";
} else {
    echo "Couldn't get the systype";
}

?>

    
```

    Example.com is powered by UNIX

        

</div>
