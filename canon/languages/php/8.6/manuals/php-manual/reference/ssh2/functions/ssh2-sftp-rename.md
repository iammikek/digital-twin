<!-- Source: PHP Documentation, php/doc-en, reference/ssh2/functions/ssh2-sftp-rename.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ssh2_sftp_rename

Rename a remote file

# Description

    bool ssh2_sftp_rename(resource $sftp, string $from, string $to)

Renames a file on the remote filesystem.

# Parameters

`sftp`  
An SSH2 SFTP resource opened by `ssh2_sftp`.

`from`  
The current file that is being renamed.

`to`  
The new file name that replaces `from`.

# Return Values

# Examples

<div class="example">

<div class="title">

Renaming a file via sftp

</div>

```
<?php
$connection = ssh2_connect('shell.example.com', 22);
ssh2_auth_password($connection, 'username', 'password');
$sftp = ssh2_sftp($connection);

ssh2_sftp_rename($sftp, '/home/username/oldname', '/home/username/newname');
?>

   
```

</div>

# See Also

rename
