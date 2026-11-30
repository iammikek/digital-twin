<!-- Source: PHP Documentation, php/doc-en, reference/pthreads/worker/getstacked.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Worker::getStacked

Gets the remaining stack size

# Description

    int Worker::getStacked()

Returns the number of tasks left on the stack

# Parameters

# Return Values

Returns the number of tasks currently waiting to be executed by the worker

# Examples

<div class="example">

<div class="title">

A basic example of `Worker::getStacked`

</div>

```
<?php
$worker = new Worker();

for ($i = 0; $i < 5; ++$i) {
    $worker->stack(new class extends Threaded {});
}

echo "There are {$worker->getStacked()} stacked tasks\n";

   
```

    There are 5 stacked tasks

       

</div>
