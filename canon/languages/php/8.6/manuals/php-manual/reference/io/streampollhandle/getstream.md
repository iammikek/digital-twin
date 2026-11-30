<!-- Source: PHP Documentation, php/doc-en, reference/io/streampollhandle/getstream.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

StreamPollHandle::getStream

Returns the stream of the handle

# Description

    resource StreamPollHandle::getStream()

Returns the stream that was passed to StreamPollHandle::\_\_construct.

# Parameters

# Return Values

Returns the stream `resource`. If the stream was closed in the meantime, the returned value is a closed resource.

# Examples

<div id="streampollhandle.getstream.example.basic" class="example">

<div class="title">

StreamPollHandle::getStream example

</div>

```
<?php
[$reader, $writer] = stream_socket_pair(STREAM_PF_UNIX, STREAM_SOCK_STREAM, STREAM_IPPROTO_IP);

$handle = new StreamPollHandle($reader);
var_dump($handle->getStream() === $reader);

fclose($reader);
var_dump(is_resource($handle->getStream()));

   
```

    bool(true)
    bool(false)

       

</div>

# See Also

Io\Poll\Watcher::getHandle

StreamPollHandle::isValid
