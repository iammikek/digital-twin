<!-- Source: PHP Documentation, php/doc-en, reference/ssh2/functions/ssh2-forward-listen.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ssh2_forward_listen

Bind a port on the remote server and listen for connections

# Description

    resource ssh2_forward_listen(resource $session, int $port, [string $host], [int $max_connections = 16])

Binds a port on the remote server and listen for connections.

# Parameters

`session`  
An SSH Session resource, obtained from a call to `ssh2_connect`.

`port`  
The port of the remote server.

`host`  

`max_connections`  

# Return Values

Returns an SSH2 Listener, .

# See Also

ssh2_forward_accept
