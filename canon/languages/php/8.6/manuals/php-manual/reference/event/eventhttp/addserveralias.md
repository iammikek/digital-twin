<!-- Source: PHP Documentation, php/doc-en, reference/event/eventhttp/addserveralias.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EventHttp::addServerAlias

Adds a server alias to the HTTP server object

# Description

    bool EventHttp::addServerAlias(string $alias)

Adds a server alias to the HTTP server object.

# Parameters

`alias`  
The alias to add.

# Return Values

# Examples

<div class="example">

<div class="title">

`EventHttp::addServerAlias` example

</div>

```
<?php
$base = new EventBase();
$http = new EventHttp($base);

$socket = socket_create(AF_INET, SOCK_STREAM, SOL_TCP);

if (!$http->bind("127.0.0.1", 8088)) {
    exit("bind(1) failed\n");
};

if (!$http->addServerAlias("local.net")) {
    exit("Failed to add server alias\n");
}

$http->setCallback("/about", function($req) {
    echo "URI: ", $req->getUri(), PHP_EOL;
    $req->sendReply(200, "OK");
});
$base->dispatch();
?>

   
```

</div>

# See Also

EventHttp::removeServerAlias
