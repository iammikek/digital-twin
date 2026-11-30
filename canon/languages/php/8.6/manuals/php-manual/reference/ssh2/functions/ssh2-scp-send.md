<!-- Source: PHP Documentation, php/doc-en, reference/ssh2/functions/ssh2-scp-send.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ssh2_scp_send

Send a file via SCP

# Description

    bool ssh2_scp_send(resource $session, string $local_file, string $remote_file, [int $create_mode = 0644])

Copy a file from the local filesystem to the remote server using the SCP protocol.

# Parameters

`session`  
An SSH connection link identifier, obtained from a call to `ssh2_connect`.

`local_file`  
Path to the local file.

`remote_file`  
Path to the remote file.

`create_mode`  
The file will be created with the mode specified by `create_mode`.

# Return Values

# Examples

<div class="example">

<div class="title">

Uploading a file via SCP

</div>

```
<?php
$connection = ssh2_connect('shell.example.com', 22);
ssh2_auth_password($connection, 'username', 'password');

ssh2_scp_send($connection, '/local/filename', '/remote/filename', 0644);
?>

   
```

</div>

# See Also

ssh2_scp_recv

copy
