<!-- Source: PHP Documentation, php/doc-en, reference/ssh2/functions/ssh2-fetch-stream.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ssh2_fetch_stream

Fetch an extended data stream

# Description

    resource ssh2_fetch_stream(resource $channel, int $streamid)

Fetches an alternate substream associated with an SSH2 channel stream. The SSH2 protocol currently defines only one substream, STDERR, which has a substream ID of `SSH2_STREAM_STDERR` (defined as 1).

# Parameters

`channel`  

`streamid`  
An SSH2 channel stream.

# Return Values

Returns the requested stream resource.

# Examples

<div class="example">

<div class="title">

Opening a shell and retrieving the stderr stream associated with it

</div>

```
<?php
$connection = ssh2_connect('shell.example.com', 22);
ssh2_auth_password($connection, 'username', 'password');

$stdio_stream = ssh2_shell($connection);
$stderr_stream = ssh2_fetch_stream($stdio_stream, SSH2_STREAM_STDERR);
?>

   
```

</div>

# See Also

ssh2_shell

ssh2_exec

ssh2_connect
