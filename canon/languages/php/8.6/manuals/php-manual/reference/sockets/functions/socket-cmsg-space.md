<!-- Source: PHP Documentation, php/doc-en, reference/sockets/functions/socket-cmsg-space.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

socket_cmsg_space

Calculate message buffer size

# Description

    int socket_cmsg_space(int $level, int $type, [int $num = 0])

Calculates the size of the buffer that should be allocated for receiving the ancillary data.

# Parameters

`level`  

`type`  

# Return Values

# See Also

`socket_recvmsg`, `socket_sendmsg`
