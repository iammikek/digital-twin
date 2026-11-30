<!-- Source: PHP Documentation, php/doc-en, reference/sockets/functions/socket-atmark.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

socket_atmark

Determines whether socket is at out-of-band mark

# Description

    bool socket_atmark(Socket $socket)

Determines whether `socket` is at out-of-band mark.

# Parameters

`socket`  
A `Socket` instance created with `socket_create`.

# Return Values

# Examples

<div class="example">

<div class="title">

Using `socket_atmark` to check if the socket is ready to read out-of-band data.

</div>

```
<?php
$socketServer = socket_create( AF_INET, SOCK_STREAM, SOL_TCP );
socket_set_option( $socketServer, SOL_SOCKET, SO_REUSEADDR, 1 );
socket_bind( $socketServer, '127.0.0.1' );
socket_listen( $socketServer );

$socketClient = socket_create( AF_INET, SOCK_STREAM, SOL_TCP );
socket_getsockname( $socketServer, $stAddr, $uPort );
socket_connect( $socketClient, $stAddr, $uPort );

$socket = socket_accept( $socketServer );
socket_shutdown( $socket, 1 );

$st = 'This is normal data.';
socket_send( $socketClient, $st, strlen( $st ), 0 );
$st = '!'; # TCP only allows one byte of urgent data.
socket_send( $socketClient, $st, strlen( $st ), MSG_OOB );
$st = 'Not so urgent.';
socket_send( $socketClient, $st, strlen( $st ), 0 );
socket_shutdown( $socketClient );

do {
    if ( socket_atmark( $socket ) ) {
        $rc = socket_recv( $socket, $st, 65536, MSG_OOB );
        echo "Received urgent data: ({$rc}) {$st}\n";
    } else {
        $rc = socket_recv( $socket, $st, 1024, 0 );
        echo "Received normal data: ({$rc}) {$st}\n";
    }
} while ( $rc > 0 );
socket_close( $socketServer );
socket_close( $socketClient );
socket_close( $socket );
?>

    
```

    Received normal data: (20) This is normal data.
    Received urgent data: (1) !
    Received normal data: (14) Not so urgent.
    Received normal data: (0)

        

</div>

# See Also

`socket_connect`, `socket_create`
