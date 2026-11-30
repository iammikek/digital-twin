<!-- Source: PHP Documentation, php/doc-en, reference/pthreads/threaded/notifyone.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Threaded::notifyOne

Synchronization

# Description

    bool Threaded::notifyOne()

Send notification to the referenced object. This unblocks at least one of the blocked threads (as opposed to unblocking all of them, as seen with Threaded::notify).

# Parameters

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
    $thread->notifyOne();
}, $my);
var_dump($my->join());
?>

   
```

    bool(true)

       

</div>
