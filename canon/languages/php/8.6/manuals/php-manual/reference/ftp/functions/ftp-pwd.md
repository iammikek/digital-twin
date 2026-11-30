<!-- Source: PHP Documentation, php/doc-en, reference/ftp/functions/ftp-pwd.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ftp_pwd

Returns the current directory name

# Description

    string ftp_pwd(FTP\Connection $ftp)

# Parameters

`ftp`  

# Return Values

Returns the current directory name or `false` on error.

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`ftp_pwd` example

</div>

```
<?php

// set up basic connection
$ftp = ftp_connect($ftp_server);

// login with username and password
$login_result = ftp_login($ftp, $ftp_user_name, $ftp_user_pass);

// change directory to public_html
ftp_chdir($ftp, 'public_html');

// print current directory
echo ftp_pwd($ftp); // /public_html

// close the connection
ftp_close($ftp);
?>

    
```

</div>

# See Also

`ftp_chdir`, `ftp_cdup`
