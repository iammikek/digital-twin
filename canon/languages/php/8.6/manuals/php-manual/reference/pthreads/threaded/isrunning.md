<!-- Source: PHP Documentation, php/doc-en, reference/pthreads/threaded/isrunning.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Threaded::isRunning

State Detection

# Description

    bool Threaded::isRunning()

Tell if the referenced object is executing

# Parameters

# Return Values

A boolean indication of state

> [!NOTE]
> An object is considered running while executing the run method

# Examples

<div class="example">

<div class="title">

Detect the state of the referenced object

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
var_dump($my->isRunning());
$my->synchronized(function($thread){
    $thread->done = true;
    $thread->notify();
}, $my);
?>

   
```

    bool(true)

       

</div>
