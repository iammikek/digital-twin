<!-- Source: PHP Documentation, php/doc-en, reference/event/eventhttprequest/senderror.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EventHttpRequest::sendError

Send an HTML error message to the client

# Description

    void EventHttpRequest::sendError(int $error, [string $reason = null])

Send an HTML error message to the client.

# Parameters

`error`  
The HTTP error code.

`reason`  
A brief explanation of the error. If `null`, the standard meaning of the error code will be used.

# Return Values

# Examples

<div class="example">

<div class="title">

`EventHttpRequest::sendError` example

</div>

```
<?php
function _http_400($req) {
    $req->sendError(400);
}

$base = new EventBase();
$http = new EventHttp($base);

$http->setCallback("/err400", "_http_400");

$http->bind("0.0.0.0", 8010);
$base->loop();
?>

   
```

</div>

# See Also

EventHttpRequest::sendReply
