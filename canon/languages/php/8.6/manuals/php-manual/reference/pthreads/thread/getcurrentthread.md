<!-- Source: PHP Documentation, php/doc-en, reference/pthreads/thread/getcurrentthread.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Thread::getCurrentThread

Identification

# Description

    Thread Thread::getCurrentThread()

Return a reference to the currently executing Thread

# Parameters

# Return Values

An object representing the currently executing Thread

# Examples

<div class="example">

<div class="title">

Return the currently executing Thread

</div>

```
<?php
class My extends Thread {
    public function run() {
        var_dump(Thread::getCurrentThread());
    }
}
$my = new My();
$my->start();
?>

   
```

    object(My)#2 (0) {
    }

       

</div>
