<!-- Source: PHP Documentation, php/doc-en, reference/io/streampollhandle/isvalid.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

StreamPollHandle::isValid

Checks whether the stream is open and not at end-of-file

# Description

    bool StreamPollHandle::isValid()

Checks whether the stream of the handle is still open and has not reached its end.

# Parameters

# Return Values

Returns `true` if the stream is open and not at end-of-file, `false` otherwise.

# Examples

<div id="streampollhandle.isvalid.example.basic" class="example">

<div class="title">

StreamPollHandle::isValid example

</div>

```
<?php
[$reader, $writer] = stream_socket_pair(STREAM_PF_UNIX, STREAM_SOCK_STREAM, STREAM_IPPROTO_IP);

$handle = new StreamPollHandle($reader);
var_dump($handle->isValid());

// The other end is closed, so the stream reaches its end.
fclose($writer);
var_dump($handle->isValid());

fclose($reader);
var_dump($handle->isValid());

   
```

    bool(true)
    bool(false)
    bool(false)

       

</div>

# See Also

Io\Poll\Watcher::isActive

feof
