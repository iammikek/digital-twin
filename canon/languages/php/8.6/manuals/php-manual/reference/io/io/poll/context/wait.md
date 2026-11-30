<!-- Source: PHP Documentation, php/doc-en, reference/io/io/poll/context/wait.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Io\Poll\Context::wait

Waits for events on the watched handles

# Description

    array Io\Poll\Context::wait([Time\Duration $timeout = null], [int $maxEvents = null])

Blocks until at least one watched handle is ready or the `timeout` expires, and returns the watchers whose events were triggered.

Unless `Io\Poll\Event::EdgeTriggered` or `Io\Poll\Event::OneShot` is used, a watcher is returned by every call for as long as its condition holds, for example until the pending data has been read. Such a watcher for `Io\Poll\Event::Read` on a stream is also returned while unread data remains in the read buffer of the stream.

If the context has no active watcher, the call returns an empty `array` once the `timeout` expires. Without a `timeout` the behavior depends on the backend: the call either returns immediately or blocks indefinitely, so it should not be relied upon.

# Parameters

`timeout`  
The maximum time to wait. A zero duration makes the method return immediately, and `null` waits without a time limit.

`maxEvents`  
The maximum number of watchers to return in one call. With `null`, the backend chooses a value based on the number of watched handles. The other watchers that are ready are not returned by this call.

# Return Values

Returns a list of the `Io\Poll\Watcher` objects that were triggered, or an empty `array` if none was. The events of each watcher are available from Io\Poll\Watcher::getTriggeredEvents and Io\Poll\Watcher::hasTriggered.

# Errors/Exceptions

Throws a ValueError if `timeout` is negative.

Throws a ValueError if `maxEvents` is less than `1` or greater than `2147483647`.

Throws an Io\Poll\FailedPollWaitException if the backend fails to wait for events.

# Examples

<div id="io-poll-context.wait.example.basic" class="example">

<div class="title">

Io\Poll\Context::wait example

</div>

```
<?php
use Io\Poll\Context;
use Io\Poll\Event;
use Time\Duration;

[$reader, $writer] = stream_socket_pair(STREAM_PF_UNIX, STREAM_SOCK_STREAM, STREAM_IPPROTO_IP);

$context = new Context();
$context->add(new StreamPollHandle($reader), [Event::Read], 'reader');
$context->add(new StreamPollHandle($writer), [Event::Write], 'writer');

// Only the writing end is ready.
foreach ($context->wait(Duration::fromMilliseconds(100)) as $watcher) {
    echo $watcher->getData(), PHP_EOL;
}

fwrite($writer, 'ping');

// Both ends are ready, but at most one watcher is returned.
var_dump(count($context->wait(Duration::fromMilliseconds(100), 1)));

   
```

    writer
    int(1)

       

</div>

# See Also

Io\Poll\Context::add

Io\Poll\Watcher::getTriggeredEvents

Time\Duration

stream_select
