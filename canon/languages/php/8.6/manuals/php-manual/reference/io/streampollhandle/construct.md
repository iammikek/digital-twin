<!-- Source: PHP Documentation, php/doc-en, reference/io/streampollhandle/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

StreamPollHandle::\_\_construct

Creates a poll handle for a stream

# Description

<div data-wrapper="1" role="StreamPollHandle">

public

</div>

<div data-wrapper="1" role="StreamPollHandle">

StreamPollHandle::\_\_construct

</div>

<div data-wrapper="1" role="StreamPollHandle">

resource

</div>

<div data-wrapper="1" role="StreamPollHandle">

stream

</div>

Creates a handle that allows `stream` to be watched by an `Io\Poll\Context`. The handle holds a reference to the stream, which therefore stays open until `fclose` is called on it.

# Parameters

`stream`  
An open stream, such as a socket created with `stream_socket_client` or `stream_socket_accept`.

# Errors/Exceptions

Throws a TypeError if `stream` is not an open stream.

# Examples

<div id="streampollhandle.construct.example.basic" class="example">

<div class="title">

StreamPollHandle::\_\_construct example

</div>

```
<?php
use Io\Poll\Context;
use Io\Poll\Event;

[$reader, $writer] = stream_socket_pair(STREAM_PF_UNIX, STREAM_SOCK_STREAM, STREAM_IPPROTO_IP);

$handle = new StreamPollHandle($reader);

$context = new Context();
$watcher = $context->add($handle, [Event::Read]);
var_dump($watcher->isActive());

   
```

    bool(true)

       

</div>

# See Also

Io\Poll\Context::add

StreamPollHandle::getStream
