<!-- Source: PHP Documentation, php/doc-en, reference/pthreads/pool/shutdown.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Pool::shutdown

Shutdown all workers

# Description

    void Pool::shutdown()

Shuts down all of the workers in the pool. This will block until all submitted tasks have been executed.

# Parameters

# Return Values

# Examples

<div class="example">

<div class="title">

Shutting down a pool

</div>

```
<?php
class Task extends Threaded
{
    public function run()
    {
        usleep(500000);
    }
}

$pool = new Pool(4);

for ($i = 0; $i < 10; ++$i) {
    $pool->submit(new Task());
}

$pool->shutdown(); // blocks until all submitted tasks have finished executing

   
```

</div>
