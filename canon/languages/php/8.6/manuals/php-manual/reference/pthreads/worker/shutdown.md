<!-- Source: PHP Documentation, php/doc-en, reference/pthreads/worker/shutdown.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Worker::shutdown

Shutdown the worker

# Description

    bool Worker::shutdown()

Shuts down the worker after executing all of the stacked tasks.

# Parameters

# Return Values

# Examples

<div class="example">

<div class="title">

Shutdown the referenced worker

</div>

```
<?php
$my = new Worker();
$my->start();
/* stack/execute tasks */
var_dump($my->shutdown());

   
```

    bool(true)

       

</div>
