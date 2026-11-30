<!-- Source: PHP Documentation, php/doc-en, reference/pthreads/thread/start.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Thread::start

Execution

# Description

    bool Thread::start([int $options])

Will start a new Thread to execute the implemented run method

# Parameters

`options`  
An optional mask of inheritance constants, by default PTHREADS_INHERIT_ALL

# Return Values

# Examples

<div class="example">

<div class="title">

Starting Threads

</div>

```
<?php
class My extends Thread {
    public function run() {
        /** ... **/
    }
}
$my = new My();
var_dump($my->start());
?>

   
```

    bool(true)

       

</div>
