<!-- Source: PHP Documentation, php/doc-en, reference/event/eventbufferevent/getinput.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EventBufferEvent::getInput

Returns underlying input buffer associated with current buffer event

# Description

    EventBuffer EventBufferEvent::getInput()

Returns underlying input buffer associated with current buffer event. An input buffer is a storage for data to read.

Note, there is also `input` property of `EventBufferEvent` class.

# Parameters

# Return Values

Returns instance of `EventBuffer` input buffer associated with current buffer event.

# Examples

<div class="example">

<div class="title">

Buffer event's read callback

</div>

```
<?php
function readcb($bev, $base) {
    $input = $bev->input; //$bev->getInput();

    while (($n = $input->remove($buf, 1024)) > 0) {
        echo $buf;
    }
}
?>

   
```

</div>

# See Also

EventBufferEvent::getOutput
