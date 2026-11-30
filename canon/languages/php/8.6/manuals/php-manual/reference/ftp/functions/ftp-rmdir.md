<!-- Source: PHP Documentation, php/doc-en, reference/ftp/functions/ftp-rmdir.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ftp_rmdir

Removes a directory

# Description

    bool ftp_rmdir(FTP\Connection $ftp, string $directory)

Removes the specified `directory` on the FTP server.

# Parameters

`ftp`  

`directory`  
The directory to delete. This must be either an absolute or relative path to an empty directory.

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`ftp_rmdir` example

</div>

```
<?php

$dir = 'www/';

// set up basic connection
$ftp = ftp_connect($ftp_server);

// login with username and password
$login_result = ftp_login($ftp, $ftp_user_name, $ftp_user_pass);

// try to delete the directory $dir
if (ftp_rmdir($ftp, $dir)) {
    echo "Successfully deleted $dir\n";
} else {
    echo "There was a problem while deleting $dir\n";
}

ftp_close($ftp);

?>

    
```

</div>

# See Also

`ftp_mkdir`
