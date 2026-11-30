<!-- Source: PHP Documentation, php/doc-en, reference/ftp/functions/ftp-login.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ftp_login

Logs in to an FTP connection

# Description

    bool ftp_login(FTP\Connection $ftp, string $username, string $password)

Logs in to the given FTP connection.

# Parameters

`ftp`  

`username`  
The username (`USER`).

`password`  
The password (`PASS`).

# Return Values

If login fails, PHP will also throw a warning.

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`ftp_login` example

</div>

```
<?php
                     
$ftp_server = "ftp.example.com";
$ftp_user = "foo";
$ftp_pass = "bar";

// set up a connection or die
$ftp = ftp_connect($ftp_server) or die("Couldn't connect to $ftp_server"); 

// try to login
if (@ftp_login($ftp, $ftp_user, $ftp_pass)) {
    echo "Connected as $ftp_user@$ftp_server\n";
} else {
    echo "Couldn't connect as $ftp_user\n";
}

// close the connection
ftp_close($ftp);  
?>
  
    
```

</div>
