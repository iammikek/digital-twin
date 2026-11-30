<!-- Source: PHP Documentation, php/doc-en, reference/gearman/gearmanclient/addserver.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

GearmanClient::addServer

Add a job server to the client

# Description

    bool GearmanClient::addServer([string $host = null], [int $port = 0], [bool $setupExceptionHandler = true])

Adds a job server to a list of servers that can be used to run a task. No socket I/O happens here; the server is simply added to the list.

# Parameters

`host`  

`port`  

# Return Values

# Examples

<div class="example">

<div class="title">

Adding two job servers

</div>

```
<?php

# Create our client object.
$gmclient= new GearmanClient();

# Add two job servers, the first on the default 4730 port
$gmclient->addServer("10.0.0.1");
$gmclient->addServer("10.0.0.2", 7003);

?>

   
```

</div>

# See Also

GearmanClient::addServers
