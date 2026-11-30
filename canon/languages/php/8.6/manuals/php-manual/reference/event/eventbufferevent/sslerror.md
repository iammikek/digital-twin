<!-- Source: PHP Documentation, php/doc-en, reference/event/eventbufferevent/sslerror.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EventBufferEvent::sslError

Returns most recent OpenSSL error reported on the buffer event

# Description

    string EventBufferEvent::sslError()

Returns most recent OpenSSL error reported on the buffer event.

> [!NOTE]
> This function is available only if `Event` is compiled with OpenSSL support.

# Parameters

# Return Values

Returns OpenSSL error string reported on the buffer event, or `false`, if there is no more error to return.

# Examples

<div class="example">

<div class="title">

`EventBufferEvent::sslError` example

</div>

```
<?php
// This callback is invoked when some event occurs on the event listener,
// e.g. connection closed, or an error occurred
function ssl_event_cb($bev, $events, $ctx) {
    if ($events & EventBufferEvent::ERROR) {
        // Fetch errors from the SSL error stack
        while ($err = $bev->sslError()) {
            fprintf(STDERR, "Bufferevent error %s.\n", $err);
        }
    }

    if ($events & (EventBufferEvent::EOF | EventBufferEvent::ERROR)) {
        $bev->free();
    }
}
?>

   
```

</div>

# See Also

EventBufferEvent::sslRenegotiate
