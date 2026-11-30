<!-- Source: PHP Documentation, php/doc-en, reference/ftp/functions/ftp-delete.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ftp_delete

Deletes a file on the FTP server

# Description

    bool ftp_delete(FTP\Connection $ftp, string $filename)

`ftp_delete` deletes the file specified by `filename` from the FTP server.

# Parameters

`ftp`  

`filename`  
The file to delete.

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`ftp_delete` example

</div>

```
<?php
$file = 'public_html/old.txt';

// set up basic connection
$ftp = ftp_connect($ftp_server);

// login with username and password
$login_result = ftp_login($ftp, $ftp_user_name, $ftp_user_pass);

// try to delete $file
if (ftp_delete($ftp, $file)) {
 echo "$file deleted successful\n";
} else {
 echo "could not delete $file\n";
}

// close the connection
ftp_close($ftp);
?>

    
```

</div>
