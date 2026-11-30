<!-- Source: PHP Documentation, php/doc-en, reference/ssh2/functions/ssh2-tunnel.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ssh2_tunnel

Open a tunnel through a remote server

# Description

    resource ssh2_tunnel(resource $session, string $host, int $port)

Open a socket stream to an arbitrary host/port by way of the currently connected SSH server.

# Parameters

`session`  
An SSH connection link identifier, obtained from a call to `ssh2_connect`.

`host`  

`port`  

# Return Values

# Examples

<div class="example">

<div class="title">

Opening a tunnel to an arbitrary host

</div>

```
<?php
$connection = ssh2_connect('shell.example.com', 22);
ssh2_auth_pubkey_file($connection, 'username', 'id_dsa.pub', 'id_dsa');

$tunnel = ssh2_tunnel($connection, '10.0.0.101', 12345);
?>

   
```

</div>

# See Also

ssh2_connect

fsockopen
