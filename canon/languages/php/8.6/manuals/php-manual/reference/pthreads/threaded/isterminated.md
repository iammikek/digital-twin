<!-- Source: PHP Documentation, php/doc-en, reference/pthreads/threaded/isterminated.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Threaded::isTerminated

State Detection

# Description

    bool Threaded::isTerminated()

Tell if the referenced object was terminated during execution; suffered fatal errors, or threw uncaught exceptions

# Parameters

# Return Values

A boolean indication of state

# Examples

<div class="example">

<div class="title">

Detect the state of the referenced object

</div>

```
<?php
class My extends Thread {
    public function run() {
        i_do_not_exist();
    }
}
$my = new My();
$my->start();
$my->join();
var_dump($my->isTerminated());
?>

   
```

    bool(true)

       

</div>
