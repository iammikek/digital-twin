<!-- Source: PHP Documentation, php/doc-en, reference/ssh2/functions/ssh2-sftp-chmod.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ssh2_sftp_chmod

Changes file mode

# Description

    bool ssh2_sftp_chmod(resource $sftp, string $filename, int $mode)

Attempts to change the mode of the specified file to that given in `mode`.

# Parameters

`sftp`  
An SSH2 SFTP resource opened by `ssh2_sftp`.

`filename`  
Path to the file.

`mode`  
Permissions on the file. See the `chmod` for more details on this parameter.

# Return Values

# Examples

<div class="example">

<div class="title">

Changing the mode of a file on a remote server

</div>

```
<?php
$connection = ssh2_connect('shell.example.com', 22);
ssh2_auth_password($connection, 'username', 'password');
$sftp = ssh2_sftp($connection);

ssh2_sftp_chmod($sftp, '/somedir/somefile', 0755);
?>

   
```

</div>

# See Also

chmod

ssh2_sftp

ssh2_connect
