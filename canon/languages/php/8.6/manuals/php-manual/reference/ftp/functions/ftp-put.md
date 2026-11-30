<!-- Source: PHP Documentation, php/doc-en, reference/ftp/functions/ftp-put.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ftp_put

Uploads a file to the FTP server

# Description

    bool ftp_put(FTP\Connection $ftp, string $remote_filename, string $local_filename, [int $mode = FTP_BINARY], [int $offset = 0])

`ftp_put` stores a local file on the FTP server.

# Parameters

`ftp`  

`remote_filename`  
The remote file path.

`local_filename`  
The local file path.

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

`ftp_put` example

</div>

```
<?php
$file = 'somefile.txt';
$remote_file = 'readme.txt';

// set up basic connection
$ftp = ftp_connect($ftp_server);

// login with username and password
$login_result = ftp_login($ftp, $ftp_user_name, $ftp_user_pass);

// upload a file
if (ftp_put($ftp, $remote_file, $file, FTP_ASCII)) {
 echo "successfully uploaded $file\n";
} else {
 echo "There was a problem while uploading $file\n";
}

// close the connection
ftp_close($ftp);
?>

    
```

</div>

# See Also

`ftp_pasv`, `ftp_fput`, `ftp_nb_fput`, `ftp_nb_put`
