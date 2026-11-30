<!-- Source: PHP Documentation, php/doc-en, reference/pthreads/thread/getcurrentthreadid.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Thread::getCurrentThreadId

Identification

# Description

    int Thread::getCurrentThreadId()

Will return the identity of the currently executing Thread

# Parameters

# Return Values

A numeric identity

# Examples

<div class="example">

<div class="title">

Return the identity of the currently executing Thread

</div>

```
<?php
class My extends Thread {
    public function run() {
        printf("%s is Thread #%lu\n", __CLASS__, Thread::getCurrentThreadId());
    }
}
$my = new My();
$my->start();
?>

   
```

    My is Thread #123456778899

       

</div>
