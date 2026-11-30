<!-- Source: PHP Documentation, php/doc-en, reference/ftp/functions/ftp-rename.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ftp_rename

Renames a file or a directory on the FTP server

# Description

    bool ftp_rename(FTP\Connection $ftp, string $from, string $to)

`ftp_rename` renames a file or a directory on the FTP server.

# Parameters

`ftp`  

`from`  
The old file/directory name.

`to`  
The new name.

# Return Values

Upon failure (such as attempting to rename a non-existent file), an `E_WARNING` error will be emitted.

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`ftp_rename` example

</div>

```
<?php
$old_file = 'somefile.txt.bak';
$new_file = 'somefile.txt';

// Set up basic connection
$ftp = ftp_connect($ftp_server);

// Login with username and password
$login_result = ftp_login($ftp, $ftp_user_name, $ftp_user_pass);

// Try to rename $old_file to $new_file
if (ftp_rename($ftp, $old_file, $new_file)) {
    echo "Successfully renamed $old_file to $new_file\n";
} else {
    echo "There was a problem while renaming $old_file to $new_file\n";
}

// Close the connection
ftp_close($ftp);

?>

    
```

</div>
