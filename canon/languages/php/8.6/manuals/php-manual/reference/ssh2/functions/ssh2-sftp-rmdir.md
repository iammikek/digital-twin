<!-- Source: PHP Documentation, php/doc-en, reference/ssh2/functions/ssh2-sftp-rmdir.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ssh2_sftp_rmdir

Remove a directory

# Description

    bool ssh2_sftp_rmdir(resource $sftp, string $dirname)

Removes a directory from the remote file server.

This function is similar to using `rmdir` with the [ssh2.sftp://](#wrappers.ssh2) wrapper.

# Parameters

`sftp`  
An SSH2 SFTP resource opened by `ssh2_sftp`.

`dirname`  

# Return Values

# Examples

<div class="example">

<div class="title">

Removing a directory on a remote server

</div>

```
<?php
$connection = ssh2_connect('shell.example.com', 22);
ssh2_auth_password($connection, 'username', 'password');
$sftp = ssh2_sftp($connection);

ssh2_sftp_rmdir($sftp, '/home/username/deltodel');
/* Or:  rmdir("ssh2.sftp://$sftp/home/username/dirtodel"); */
?>

   
```

</div>

# See Also

rmdir

ssh2_sftp_mkdir
