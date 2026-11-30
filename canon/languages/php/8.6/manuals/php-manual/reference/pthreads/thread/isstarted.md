<!-- Source: PHP Documentation, php/doc-en, reference/pthreads/thread/isstarted.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Thread::isStarted

State Detection

# Description

    bool Thread::isStarted()

Tell if the referenced Thread was started

# Parameters

# Return Values

# Examples

<div class="example">

<div class="title">

Tell if the referenced Thread was started

</div>

```
<?php
$worker = new Worker();
$worker->start();
var_dump($worker->isStarted());
?>

   
```

    bool(true)

       

</div>
