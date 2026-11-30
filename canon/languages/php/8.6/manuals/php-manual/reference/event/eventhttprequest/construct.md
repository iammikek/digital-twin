<!-- Source: PHP Documentation, php/doc-en, reference/event/eventhttprequest/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EventHttpRequest::\_\_construct

Constructs EventHttpRequest object

# Description

    EventHttpRequest::__construct(callable $callback, [mixed $data = null])

Constructs EventHttpRequest object.

# Parameters

`callback`  
Gets invoked on requesting path. Should match the following prototype:

    void callback([EventHttpRequest $req = null], [mixed $arg = null])

`data`  
User custom data passed to the callback.

# Examples

<div class="example">

<div class="title">

`EventHttpRequest::__construct` example

</div>

```
<?php

function _request_handler($req, $base) {
    echo __FUNCTION__, PHP_EOL;

    if (is_null($req)) {
        echo "Timed out\n";
    } else {
        $response_code = $req->getResponseCode();

        if ($response_code == 0) {
            echo "Connection refused\n";
        } elseif ($response_code != 200) {
            echo "Unexpected response: $response_code\n";
        } else {
            echo "Success: $response_code\n";
            $buf = $req->getInputBuffer();
            echo "Body:\n";
            while ($s = $buf->readLine(EventBuffer::EOL_ANY)) {
                echo $s, PHP_EOL;
            }
        }
    }

    $base->exit(NULL);
}


$address = "127.0.0.1";
$port = 80;

$base = new EventBase();
$conn = new EventHttpConnection($base, NULL, $address, $port);
$conn->setTimeout(5);
$req = new EventHttpRequest("_request_handler", $base);

$req->addHeader("Host", $address, EventHttpRequest::OUTPUT_HEADER);
$req->addHeader("Content-Length", "0", EventHttpRequest::OUTPUT_HEADER);
$conn->makeRequest($req, EventHttpRequest::CMD_GET, "/index.cphp");

$base->loop();
?>

   
```

</div>

# See Also

EventHttpRequest::cancel

EventHttpRequest::addHeader
