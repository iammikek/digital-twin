<!-- Source: PHP Documentation, php/doc-en, reference/spl/splqueue.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

The SplQueue class provides the main functionalities of a queue implemented using a doubly linked list by setting the iterator mode to `SplDoublyLinkedList::IT_MODE_FIFO`.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

SplQueue

</div>

<div data-wrapper="1" role="class">

extends

</div>

<div data-wrapper="1" role="class">

SplDoublyLinkedList

</div>

<div role="class" data-wrapper="1" role="comment">

Inherited constants

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

<div role="class" data-wrapper="1" role="comment">

Inherited methods

</div>

# Examples

<div class="example" role="class">

<div class="title">

`SplQueue` example

</div>

```
<?php
$q = new SplQueue();
$q[] = 1;
$q[] = 2;
$q[] = 3;
foreach ($q as $elem)  {
 echo $elem."\n";
}
?>

     
```

          
    1
    2
    3

         

</div>

<div class="example" role="class">

<div class="title">

Efficiently handling tasks with `SplQueue`

</div>

```
<?php
$q = new SplQueue();
$q->setIteratorMode(SplQueue::IT_MODE_DELETE);
// ... enqueue some tasks on the queue ...
// process them
foreach ($q as $task) {
    // ... process $task ...
    // add new tasks on the queue
    $q[] = $newTask;
    // ...
}
?>

     
```

</div>
