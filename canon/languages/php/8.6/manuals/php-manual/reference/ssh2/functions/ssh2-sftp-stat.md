<!-- Source: PHP Documentation, php/doc-en, reference/ssh2/functions/ssh2-sftp-stat.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ssh2_sftp_stat

Stat a file on a remote filesystem

# Description

    array ssh2_sftp_stat(resource $sftp, string $path)

Stats a file on the remote filesystem following any symbolic links.

This function is similar to using the `stat` function with the [ssh2.sftp://](#wrappers.ssh2) wrapper and returns the same values.

# Parameters

`sftp`  
An SSH2 SFTP resource opened by `ssh2_sftp`.

`path`  

# Return Values

Returns an array of statistics for the given file on success. See the documentation for `stat` for details on the values which may be returned.

# Examples

<div class="example">

<div class="title">

Stating a file via SFTP

</div>

```
<?php
$connection = ssh2_connect('shell.example.com', 22);
ssh2_auth_password($connection, 'username', 'password');

$sftp = ssh2_sftp($connection);
$statinfo = ssh2_sftp_stat($sftp, '/path/to/file');

$filesize = $statinfo['size'];
$group = $statinfo['gid'];
$owner = $statinfo['uid'];
$atime = $statinfo['atime'];
$mtime = $statinfo['mtime'];
$mode = $statinfo['mode'];
?>

   
```

</div>

# See Also

ssh2_sftp_lstat

lstat

stat
