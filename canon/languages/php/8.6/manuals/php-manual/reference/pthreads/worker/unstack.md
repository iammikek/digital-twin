<!-- Source: PHP Documentation, php/doc-en, reference/pthreads/worker/unstack.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Worker::unstack

Unstacking work

# Description

    int Worker::unstack()

Removes the first task (the oldest one) in the stack.

# Parameters

# Return Values

The new size of the stack.

# Changelog

| Version | Description |
|----|----|
| PECL pthreads 3.0.0 | The parameter to specify the task to unstack has been removed. Now, only the first task in the stack is removed. |

# Examples

<div class="example">

<div class="title">

Removing objects from the stack of Workers

</div>

```
<?php
$my = new Worker();
$work = new class extends Threaded {};

var_dump($my->stack($work));
var_dump($my->unstack());

   
```

    int(1)
    int(0)

       

</div>
