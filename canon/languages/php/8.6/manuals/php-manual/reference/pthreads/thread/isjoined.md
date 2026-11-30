<!-- Source: PHP Documentation, php/doc-en, reference/pthreads/thread/isjoined.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Thread::isJoined

State Detection

# Description

    bool Thread::isJoined()

Tell if the referenced Thread has been joined

# Parameters

# Return Values

# Examples

<div class="example">

<div class="title">

Detect the state of the referenced Thread

</div>

```
<?php
class My extends Thread {
    public function run() {
        $this->synchronized(function($thread){
            if (!$thread->done)
                $thread->wait();
        }, $this);
    }
}
$my = new My();
$my->start();
var_dump($my->isJoined());
$my->synchronized(function($thread){
    $thread->done = true;
    $thread->notify();
}, $my);
?>

   
```

    bool(false)

       

</div>
