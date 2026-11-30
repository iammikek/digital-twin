<!-- Source: PHP Documentation, php/doc-en, reference/ftp/functions/ftp-mkdir.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ftp_mkdir

Creates a directory

# Description

    string ftp_mkdir(FTP\Connection $ftp, string $directory)

Creates the specified `directory` on the FTP server.

# Parameters

`ftp`  

`directory`  
The name of the directory that will be created.

# Return Values

Returns the newly created directory name on success or `false` on error.

# Errors/Exceptions

Emits an `E_WARNING` level error if the directory already exists or the relevant permissions prevent creating the directory.

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`ftp_mkdir` example

</div>

```
<?php

$dir = 'www';

// set up basic connection
$ftp = ftp_connect($ftp_server);

// login with username and password
$login_result = ftp_login($ftp, $ftp_user_name, $ftp_user_pass);

// try to create the directory $dir
if (ftp_mkdir($ftp, $dir)) {
 echo "successfully created $dir\n";
} else {
 echo "There was a problem while creating $dir\n";
}

// close the connection
ftp_close($ftp);
?>

    
```

</div>

# See Also

`ftp_rmdir`
