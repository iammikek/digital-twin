<!-- Source: PHP Documentation, php/doc-en, reference/ftp/functions/ftp-chmod.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ftp_chmod

Set permissions on a file via FTP

# Description

    int ftp_chmod(FTP\Connection $ftp, int $permissions, string $filename)

Sets the permissions on the specified remote file to `permissions`.

# Parameters

`ftp`  

`permissions`  
The new permissions, given as an *octal* value.

`filename`  
The remote file.

# Return Values

Returns the new file permissions on success or `false` on error.

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`ftp_chmod` example

</div>

```
<?php
$file = 'public_html/index.php';

// set up basic connection
$ftp = ftp_connect($ftp_server);

// login with username and password
$login_result = ftp_login($ftp, $ftp_user_name, $ftp_user_pass);

// try to chmod $file to 644
if (ftp_chmod($ftp, 0644, $file) !== false) {
 echo "$file chmoded successfully to 644\n";
} else {
 echo "could not chmod $file\n";
}

// close the connection
ftp_close($ftp);
?>

    
```

</div>

# See Also

`chmod`
