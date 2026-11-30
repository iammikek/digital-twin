<!-- Source: PHP Documentation, php/doc-en, reference/ftp/functions/ftp-size.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ftp_size

Returns the size of the given file

# Description

    int ftp_size(FTP\Connection $ftp, string $filename)

`ftp_size` returns the size of the given file in bytes.

> [!NOTE]
> Not all servers support this feature.

# Parameters

`ftp`  

`filename`  
The remote file.

# Return Values

Returns the file size on success, or -1 on error.

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`ftp_size` example

</div>

```
<?php

$file = 'somefile.txt';

// set up basic connection
$ftp = ftp_connect($ftp_server);

// login with username and password
$login_result = ftp_login($ftp, $ftp_user_name, $ftp_user_pass);

// get the size of $file
$res = ftp_size($ftp, $file);

if ($res != -1) {
    echo "size of $file is $res bytes";
} else {
    echo "couldn't get the size";
}

// close the connection
ftp_close($ftp);

?>

    
```

</div>

# See Also

`ftp_rawlist`
