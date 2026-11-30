<!-- Source: PHP Documentation, php/doc-en, reference/ssh2/functions/ssh2-send-eof.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ssh2_send_eof

Send EOF to stream

# Description

    bool ssh2_send_eof(resource $channel)

Sends an EOF to the stream; this is typically used to close standard input, while keeping output and error alive. For example, one can send a remote process some data over standard input, close it to start processing, and still be able to read out the results without creating additional files.

# Parameters

`channel`  
An SSH stream; can be acquired through functions like `ssh2_fetch_stream` or `ssh2_connect`.

# Return Values

# See Also

ssh2_fetch_stream
