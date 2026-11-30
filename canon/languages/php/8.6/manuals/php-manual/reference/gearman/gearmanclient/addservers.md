<!-- Source: PHP Documentation, php/doc-en, reference/gearman/gearmanclient/addservers.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

GearmanClient::addServers

Add a list of job servers to the client

# Description

    bool GearmanClient::addServers([string $servers = null], [bool $setupExceptionHandler = true])

Adds a list of job servers that can be used to run a task. No socket I/O happens here; the servers are simply added to the full list of servers.

# Parameters

`servers`  
A comma-separated list of servers, each server specified in the format '`host:port`'.

# Return Values

# Examples

<div class="example">

<div class="title">

Add two job servers

</div>

```
<?php

# Create our client object.
$gmclient= new GearmanClient();

# Add multiple job servers, the first on the default 4730 port
$gmclient->addServers("10.0.0.1,10.0.0.2:7003");

?>

   
```

</div>

# See Also

GearmanClient::addServer
