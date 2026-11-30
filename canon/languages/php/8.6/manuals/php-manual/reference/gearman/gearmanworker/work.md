<!-- Source: PHP Documentation, php/doc-en, reference/gearman/gearmanworker/work.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

GearmanWorker::work

Wait for and perform jobs

# Description

    bool GearmanWorker::work()

Waits for a job to be assigned and then calls the appropriate callback function. Issues an `E_WARNING` with the last Gearman error if the return code is not one of `GEARMAN_SUCCESS`, `GEARMAN_IO_WAIT`, or `GEARMAN_WORK_FAIL`.

# Parameters

# Return Values

# Examples

<div class="example">

<div class="title">

GearmanWorker::work example

</div>

```
<?php

# create the worker
$worker = new GearmanWorker();

# add the default job server (localhost)
$worker->addServer();

# add the reverse function
$worker->addFunction("reverse", "my_reverse_function");

# start te worker listening for job submissions
while ($worker->work());

function my_reverse_function($job)
{
  return strrev($job->workload());
}

?>

   
```

</div>

# See Also

GearmanWorker::addFunction
