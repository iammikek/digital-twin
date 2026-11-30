<!-- Source: PHP Documentation, php/doc-en, reference/ftp/functions/ftp-site.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ftp_site

Sends a SITE command to the server

# Description

    bool ftp_site(FTP\Connection $ftp, string $command)

`ftp_site` sends the given `SITE` command to the FTP server.

`SITE` commands are not standardized, and vary from server to server. They are useful for handling such things as file permissions and group membership.

# Parameters

`ftp`  

`command`  
The SITE command. Note that this parameter isn't escaped so there may be some issues with filenames containing spaces and other characters.

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

Sending a SITE command to an ftp server

</div>

```
<?php
// Connect to FTP server
$ftp = ftp_connect('ftp.example.com');
if (!$ftp) die('Unable to connect to ftp.example.com');

// Login as "user" with password "pass"
if (!ftp_login($ftp, 'user', 'pass')) die('Error logging into ftp.example.com');

// Issue: "SITE CHMOD 0600 /home/user/privatefile" command to ftp server
if (ftp_site($ftp, 'CHMOD 0600 /home/user/privatefile')) {
   echo "Command executed successfully.\n";
} else {
   die('Command failed.');
}
?>

    
```

</div>

# See Also

`ftp_raw`
