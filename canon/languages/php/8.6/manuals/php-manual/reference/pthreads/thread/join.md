<!-- Source: PHP Documentation, php/doc-en, reference/pthreads/thread/join.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Thread::join

Synchronization

# Description

    bool Thread::join()

Causes the calling context to wait for the referenced Thread to finish executing

# Parameters

# Return Values

# Examples

<div class="example">

<div class="title">

Join with the referenced Thread

</div>

```
<?php
class My extends Thread {
    public function run() {
        /* ... */
    }
}
$my = new My();
$my->start();
/* ... */
var_dump($my->join());
/* ... */
?>

   
```

    bool(true)

       

</div>
