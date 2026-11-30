<!-- Source: PHP Documentation, php/doc-en, reference/ssh2/functions/ssh2-sftp-symlink.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ssh2_sftp_symlink

Create a symlink

# Description

    bool ssh2_sftp_symlink(resource $sftp, string $target, string $link)

Creates a symbolic link named `link` on the remote filesystem pointing to `target`.

# Parameters

`sftp`  
An SSH2 SFTP resource opened by `ssh2_sftp`.

`target`  
Target of the symbolic link.

`link`  

# Return Values

# Examples

<div class="example">

<div class="title">

Creating a symbolic link

</div>

```
<?php
$connection = ssh2_connect('shell.example.com', 22);
ssh2_auth_password($connection, 'username', 'password');
$sftp = ssh2_sftp($connection);

ssh2_sftp_symlink($sftp, '/var/run/mysql.sock', '/tmp/mysql.sock');
?>

   
```

</div>

# See Also

ssh2_sftp_readlink

symlink
