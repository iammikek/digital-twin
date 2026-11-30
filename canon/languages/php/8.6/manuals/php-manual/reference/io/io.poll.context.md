<!-- Source: PHP Documentation, php/doc-en, reference/io/io.poll.context.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

A polling context watches a set of handles and reports which of them are ready for reading or writing. It is the entry point of the polling API: handles are registered with Io\Poll\Context::add, and Io\Poll\Context::wait blocks until one of them is ready.

</div>

<div data-wrapper="1" role="class">

The context relies on the polling mechanism of the operating system, represented by the Io\Poll\Backend enum. Unlike `stream_select`, the set of watched streams is kept between calls instead of being passed again on each of them.

</div>

<div data-wrapper="1" role="class">

Objects of this class cannot be cloned or serialized.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

Io\Poll

</div>

<div data-wrapper="1" role="class">

final

</div>

<div data-wrapper="1" role="class">

Context

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Examples

<div id="io-poll-context.examples.basic" class="example" role="class">

<div class="title">

Waiting for a stream to become readable

</div>

```
<?php
use Io\Poll\Context;
use Io\Poll\Event;
use Time\Duration;

[$reader, $writer] = stream_socket_pair(STREAM_PF_UNIX, STREAM_SOCK_STREAM, STREAM_IPPROTO_IP);

$context = new Context();
$context->add(new StreamPollHandle($reader), [Event::Read], 'reader');

// Nothing can be read yet, so the wait times out.
var_dump(count($context->wait(Duration::fromMilliseconds(10))));

fwrite($writer, 'ping');

foreach ($context->wait(Duration::fromSeconds(1)) as $watcher) {
    $stream = $watcher->getHandle()->getStream();
    echo $watcher->getData(), ': ', fread($stream, 1024), PHP_EOL;
}

    
```

    int(0)
    reader: ping

        

</div>
