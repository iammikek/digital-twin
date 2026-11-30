<!-- Source: PHP Documentation, php/doc-en, reference/event/eventutil/getlastsocketerrno.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EventUtil::getLastSocketErrno

Returns the most recent socket error number

# Description

    int EventUtil::getLastSocketErrno([mixed $socket = null])

Returns the most recent socket error number( `errno` ).

# Parameters

`socket`  
Socket resource, stream or a file descriptor of a socket.

# Return Values

Returns the most recent socket error number( `errno` ).

# See Also

EventUtil::getLastSocketError
