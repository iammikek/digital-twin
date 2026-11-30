<!-- Source: PHP Documentation, php/doc-en, reference/spl/splstack.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

The SplStack class provides the main functionalities of a stack implemented using a doubly linked list by setting the iterator mode to `SplDoublyLinkedList::IT_MODE_LIFO`.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

SplStack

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

Inherited methods

</div>

# Examples

<div class="example" role="class">

<div class="title">

`SplStack` example

</div>

```
<?php
$q = new SplStack();
$q[] = 1;
$q[] = 2;
$q[] = 3;
foreach ($q as $elem)  {
 echo $elem."\n";
}
?>

     
```

    3
    2
    1

         

</div>
