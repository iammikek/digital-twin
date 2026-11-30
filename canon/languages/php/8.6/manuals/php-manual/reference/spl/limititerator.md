<!-- Source: PHP Documentation, php/doc-en, reference/spl/limititerator.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

The `LimitIterator` class allows iteration over a limited subset of items in an `Iterator`.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

LimitIterator

</div>

<div data-wrapper="1" role="class">

extends

</div>

<div data-wrapper="1" role="class">

IteratorIterator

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

`LimitIterator` usage example

</div>

```
<?php

// Create an iterator to be limited
$fruits = new ArrayIterator(array(
    'apple',
    'banana',
    'cherry',
    'damson',
    'elderberry'
));

// Loop over first three fruits only
foreach (new LimitIterator($fruits, 0, 3) as $fruit) {
    var_dump($fruit);
}

echo "\n";

// Loop from third fruit until the end
// Note: offset starts from zero for apple
foreach (new LimitIterator($fruits, 2) as $fruit) {
    var_dump($fruit);
}

?>

    
```

    string(5) "apple"
    string(6) "banana"
    string(6) "cherry"

    string(6) "cherry"
    string(6) "damson"
    string(10) "elderberry"

         

</div>
