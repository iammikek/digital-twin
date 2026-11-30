<!-- Source: PHP Documentation, php/doc-en, reference/pthreads/thread/getthreadid.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Thread::getThreadId

Identification

# Description

    int Thread::getThreadId()

Will return the identity of the referenced Thread

# Parameters

# Return Values

A numeric identity

# Examples

<div class="example">

<div class="title">

Return the identity of the referenced Thread

</div>

```
<?php
class My extends Thread {
    public function run() {
        printf("%s is Thread #%lu\n", __CLASS__, $this->getThreadId());
    }
}
$my = new My();
$my->start();
?>

   
```

    My is Thread #123456778899

       

</div>
