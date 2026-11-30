<!-- Source: PHP Documentation, php/doc-en, reference/gearman/gearmanworker/addservers.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

GearmanWorker::addServers

Add job servers

# Description

    bool GearmanWorker::addServers([string $servers = null], [bool $setupExceptionHandler = true])

Adds one or more job servers to this worker. These go into a list of servers that can be used to run jobs. No socket I/O happens here.

# Parameters

`servers`  
A comma separated list of job servers in the format host:port. If no port is specified, it defaults to 4730.

# Return Values

# Examples

<div class="example">

<div class="title">

Add two job servers

</div>

```
<?php

$worker= new GearmanWorker();
$worker->addServers("10.0.0.1,10.0.0.2:7003");

?>

   
```

</div>

# See Also

GearmanWorker::addServer
