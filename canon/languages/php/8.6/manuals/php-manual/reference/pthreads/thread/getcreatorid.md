<!-- Source: PHP Documentation, php/doc-en, reference/pthreads/thread/getcreatorid.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Thread::getCreatorId

Identification

# Description

    int Thread::getCreatorId()

Will return the identity of the Thread that created the referenced Thread

# Parameters

# Return Values

A numeric identity

# Examples

<div class="example">

<div class="title">

Return the identity of the Thread or Process that created the referenced Thread

</div>

```
<?php
class My extends Thread {
    public function run() {
        printf("%s created by Thread #%lu\n", __CLASS__, $this->getCreatorId());
    }
}
$my = new My();
$my->start();
?>

   
```

    My created by Thread #123456778899

       

</div>
