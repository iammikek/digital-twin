<!-- Source: PHP Documentation, php/doc-en, reference/ssh2/functions/ssh2-sftp.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ssh2_sftp

Initialize SFTP subsystem

# Description

    resource ssh2_sftp(resource $session)

Request the SFTP subsystem from an already connected SSH2 server.

# Parameters

`session`  
An SSH connection link identifier, obtained from a call to `ssh2_connect`.

# Return Values

This method returns an `SSH2 SFTP` resource for use with all other ssh2_sftp\_\*() methods and the [ssh2.sftp://](#wrappers.ssh2) fopen wrapper, .

# Examples

<div class="example">

<div class="title">

Opening a file via SFTP

</div>

```
<?php
$connection = ssh2_connect('shell.example.com', 22);
ssh2_auth_password($connection, 'username', 'password');

$sftp = ssh2_sftp($connection);

$stream = fopen('ssh2.sftp://' . intval($sftp) . '/path/to/file', 'r');
?>

   
```

</div>

# See Also

ssh2_scp_recv

ssh2_scp_send
