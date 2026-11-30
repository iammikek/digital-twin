<!-- Source: PHP Documentation, php/doc-en, reference/gearman/gearmanworker/addserver.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

GearmanWorker::addServer

Add a job server

# Description

    bool GearmanWorker::addServer([string $host = null], [int $port = 0], [bool $setupExceptionHandler = true])

Adds a job server to this worker. This goes into a list of servers than can be used to run jobs. No socket I/O happens here.

# Parameters

`host`  

`port`  

# Return Values

# Examples

<div class="example">

<div class="title">

Add alternate Gearman servers

</div>

```
<?php
$worker= new GearmanWorker();
$worker->addServer("10.0.0.1");
$worker->addServer("10.0.0.2", 7003);
?>

   
```

</div>

# See Also

GearmanWorker::addServers
