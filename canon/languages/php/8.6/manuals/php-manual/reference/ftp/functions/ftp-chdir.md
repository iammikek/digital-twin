<!-- Source: PHP Documentation, php/doc-en, reference/ftp/functions/ftp-chdir.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ftp_chdir

Changes the current directory on a FTP server

# Description

    bool ftp_chdir(FTP\Connection $ftp, string $directory)

Changes the current directory to the specified one.

# Parameters

`ftp`  

`directory`  
The target directory.

# Return Values

If changing directory fails, PHP will also throw a warning.

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`ftp_chdir` example

</div>

```
<?php

// set up basic connection
$ftp = ftp_connect($ftp_server); 

// login with username and password
$login_result = ftp_login($ftp, $ftp_user_name, $ftp_user_pass); 

// check connection
if ((!$ftp) || (!$login_result)) {
    die("FTP connection has failed !");
}

echo "Current directory: " . ftp_pwd($ftp) . "\n";

// try to change the directory to somedir
if (ftp_chdir($ftp, "somedir")) {
    echo "Current directory is now: " . ftp_pwd($ftp) . "\n";
} else { 
    echo "Couldn't change directory\n";
}

// close the connection
ftp_close($ftp);
?>

    
```

</div>

# See Also

`ftp_cdup`, `ftp_pwd`
