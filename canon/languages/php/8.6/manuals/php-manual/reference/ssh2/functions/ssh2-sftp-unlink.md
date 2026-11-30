<!-- Source: PHP Documentation, php/doc-en, reference/ssh2/functions/ssh2-sftp-unlink.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ssh2_sftp_unlink

Delete a file

# Description

    bool ssh2_sftp_unlink(resource $sftp, string $filename)

Deletes a file on the remote filesystem.

# Parameters

`sftp`  
An SSH2 SFTP resource opened by `ssh2_sftp`.

`filename`  

# Return Values

# Examples

<div class="example">

<div class="title">

Deleting a file

</div>

```
<?php
$connection = ssh2_connect('shell.example.com', 22);
ssh2_auth_password($connection, 'username', 'password');
$sftp = ssh2_sftp($connection);

ssh2_sftp_unlink($sftp, '/home/username/stale_file');
?>

   
```

</div>

# See Also

unlink
