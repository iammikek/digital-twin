<!-- Source: PHP Documentation, php/doc-en, reference/ftp/functions/ftp-cdup.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ftp_cdup

Changes to the parent directory

# Description

    bool ftp_cdup(FTP\Connection $ftp)

Changes to the parent directory.

# Parameters

`ftp`  

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`ftp_cdup` example

</div>

```
<?php
// set up basic connection
$ftp = ftp_connect($ftp_server);

// login with username and password
$login_result = ftp_login($ftp, $ftp_user_name, $ftp_user_pass);

// change the current directory to html
ftp_chdir($ftp, 'html');

echo ftp_pwd($ftp); // /html 

// return to the parent directory
if (ftp_cdup($ftp)) { 
  echo "cdup successful\n";
} else {
  echo "cdup not successful\n";
}

echo ftp_pwd($ftp); // /

ftp_close($ftp);
?>

    
```

</div>

# See Also

`ftp_chdir`, `ftp_pwd`
