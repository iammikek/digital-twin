<!-- Source: PHP Documentation, php/doc-en, reference/event/eventhttp/setdefaultcallback.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EventHttp::setDefaultCallback

Sets default callback to handle requests that are not caught by specific callbacks

# Description

    void EventHttp::setDefaultCallback(string $cb, [string $arg])

Sets default callback to handle requests that are not caught by specific callbacks

# Parameters

`cb`  
The callback `callable`. It should match the following prototype:

    void callback([EventHttpRequest $req = NULL], [mixed $arg = NULL])

`req`  
`EventHttpRequest` object.

`arg`  
Custom data.

`arg`  
User custom data passed to the callback.

# Return Values

# Examples

<div class="example">

<div class="title">

`EventHttp::setDefaultCallback` example

</div>

```
<?php
$base = new EventBase();
$http = new EventHttp($base);

$socket = socket_create(AF_INET, SOCK_STREAM, SOL_TCP);

if (!$http->bind("127.0.0.1", 8088)) {
    exit("bind(1) failed\n");
};

$http->setDefaultCallback(function($req) {
    echo "URI: ", $req->getUri(), PHP_EOL;
    $req->sendReply(200, "OK");
});

$base->dispatch();
?>

   
```

</div>

# See Also

EventHttp::setCallback
