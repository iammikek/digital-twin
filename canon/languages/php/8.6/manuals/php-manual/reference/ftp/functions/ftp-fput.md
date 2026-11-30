<!-- Source: PHP Documentation, php/doc-en, reference/ftp/functions/ftp-fput.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ftp_fput

Uploads from an open file to the FTP server

# Description

    bool ftp_fput(FTP\Connection $ftp, string $remote_filename, resource $stream, [int $mode = FTP_BINARY], [int $offset = 0])

`ftp_fput` uploads the data from a file pointer to a remote file on the FTP server.

# Parameters

`ftp`  

`remote_filename`  
The remote file path.

`stream`  
An open file pointer on the local file. Reading stops at end of file.

`mode`  
The transfer mode. Must be either `FTP_ASCII` or `FTP_BINARY`.

`offset`  
The position in the remote file to start uploading to.

# Return Values

# Errors/Exceptions

# Changelog

| Version | Description |
|----|----|
| 7.3.0 | The `mode` parameter is now optional. Formerly it has been mandatory. |

# Examples

<div class="example">

<div class="title">

`ftp_fput` example

</div>

```
<?php

// open some file for reading
$file = 'somefile.txt';
$fp = fopen($file, 'r');

// set up basic connection
$ftp = ftp_connect($ftp_server);

// login with username and password
$login_result = ftp_login($ftp, $ftp_user_name, $ftp_user_pass);

// try to upload $file
if (ftp_fput($ftp, $file, $fp, FTP_ASCII)) {
    echo "Successfully uploaded $file\n";
} else {
    echo "There was a problem while uploading $file\n";
}

// close the connection and the file handler
ftp_close($ftp);
fclose($fp);

?>

    
```

</div>

# See Also

`ftp_put`, `ftp_nb_fput`, `ftp_nb_put`
