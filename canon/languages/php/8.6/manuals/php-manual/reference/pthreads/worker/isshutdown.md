<!-- Source: PHP Documentation, php/doc-en, reference/pthreads/worker/isshutdown.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Worker::isShutdown

State Detection

# Description

    bool Worker::isShutdown()

Whether the worker has been shutdown or not.

# Parameters

# Return Values

Returns whether the worker has been shutdown or not.

# Examples

<div class="example">

<div class="title">

Detect the state of a worker

</div>

```
<?php
$worker = new Worker();
$worker->start();

var_dump($worker->isShutdown());

$worker->shutdown();

var_dump($worker->isShutdown());

   
```

    bool(false)
    bool(true)

       

</div>
