<!-- Source: PHP Documentation, php/doc-en, reference/pthreads/threaded/wait.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Threaded::wait

Synchronization

# Description

    bool Threaded::wait([int $timeout])

Will cause the calling context to wait for notification from the referenced object

# Parameters

`timeout`  
An optional timeout in microseconds

# Return Values

# Examples

<div class="example">

<div class="title">

Notifications and Waiting

</div>

```
<?php
class My extends Thread {
    public function run() {
        /** cause this thread to wait **/
        $this->synchronized(function($thread){
            if (!$thread->done)
                $thread->wait();
        }, $this);
    }
}
$my = new My();
$my->start();
/** send notification to the waiting thread **/
$my->synchronized(function($thread){
    $thread->done = true;
    $thread->notify();
}, $my);
var_dump($my->join());
?>

   
```

    bool(true)

       

</div>
