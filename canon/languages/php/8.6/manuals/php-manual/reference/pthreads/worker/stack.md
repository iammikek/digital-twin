<!-- Source: PHP Documentation, php/doc-en, reference/pthreads/worker/stack.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Worker::stack

Stacking work

# Description

    int Worker::stack(Threaded $work)

Appends the new work to the stack of the referenced worker.

# Parameters

`work`  
A `Threaded` object to be executed by the worker.

# Return Values

The new size of the stack.

# Examples

<div class="example">

<div class="title">

Stacking a task for execution onto a worker

</div>

```
<?php
$worker = new Worker();
$work = new class extends Threaded {};

var_dump($worker->stack($work));
   
```

    int(1)

       

</div>
