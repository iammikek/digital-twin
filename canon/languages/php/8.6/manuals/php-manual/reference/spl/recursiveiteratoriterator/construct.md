<!-- Source: PHP Documentation, php/doc-en, reference/spl/recursiveiteratoriterator/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

RecursiveIteratorIterator::\_\_construct

Construct a RecursiveIteratorIterator

# Description

<div data-wrapper="1" role="RecursiveIteratorIterator">

public

</div>

<div data-wrapper="1" role="RecursiveIteratorIterator">

RecursiveIteratorIterator::\_\_construct

</div>

<div data-wrapper="1" role="RecursiveIteratorIterator">

Traversable

</div>

<div data-wrapper="1" role="RecursiveIteratorIterator">

iterator

</div>

<div data-wrapper="1" role="RecursiveIteratorIterator">

int

</div>

<div data-wrapper="1" role="RecursiveIteratorIterator">

mode

</div>

<div data-wrapper="1" role="RecursiveIteratorIterator">

RecursiveIteratorIterator::LEAVES_ONLY

</div>

<div data-wrapper="1" role="RecursiveIteratorIterator">

int

</div>

<div data-wrapper="1" role="RecursiveIteratorIterator">

flags

</div>

<div data-wrapper="1" role="RecursiveIteratorIterator">

0

</div>

Creates a `RecursiveIteratorIterator` from a `RecursiveIterator`.

# Parameters

`iterator`  
The iterator being constructed from. Either a `RecursiveIterator` or `IteratorAggregate`.

`mode`  
Optional mode. Possible values are `RecursiveIteratorIterator::LEAVES_ONLY` - The default. Lists only leaves in iteration., `RecursiveIteratorIterator::SELF_FIRST` - Lists leaves and parents in iteration with parents coming first., `RecursiveIteratorIterator::CHILD_FIRST` - Lists leaves and parents in iteration with leaves coming first.

`flags`  
Optional flag. Possible values are `RecursiveIteratorIterator::CATCH_GET_CHILD` which will then ignore exceptions thrown in calls to RecursiveIteratorIterator::callGetChildren.

# Examples

<div id="recursiveiteratoriterator.example.basic" class="example">

<div class="title">

Iterating a RecursiveIteratorIterator

</div>

```
<?php
$array = array(
    array(
        array(
            array(
                'leaf-0-0-0-0',
                'leaf-0-0-0-1'
            ),
            'leaf-0-0-0'
        ),
        array(
            array(
                'leaf-0-1-0-0',
                'leaf-0-1-0-1'
            ),
            'leaf-0-1-0'
        ),
        'leaf-0-0'
    )
);

$iterator = new RecursiveIteratorIterator(
    new RecursiveArrayIterator($array),
    $mode
);
foreach ($iterator as $key => $leaf) {
    echo "$key => $leaf", PHP_EOL;
}
?>

    
```

Output with `$mode = RecursiveIteratorIterator::LEAVES_ONLY`

    0 => leaf-0-0-0-0
    1 => leaf-0-0-0-1
    0 => leaf-0-0-0
    0 => leaf-0-1-0-0
    1 => leaf-0-1-0-1
    0 => leaf-0-1-0
    0 => leaf-0-0

        

Output with `$mode = RecursiveIteratorIterator::SELF_FIRST`

    0 => Array
    0 => Array
    0 => Array
    0 => leaf-0-0-0-0
    1 => leaf-0-0-0-1
    1 => leaf-0-0-0
    1 => Array
    0 => Array
    0 => leaf-0-1-0-0
    1 => leaf-0-1-0-1
    1 => leaf-0-1-0
    2 => leaf-0-0

        

Output with `$mode = RecursiveIteratorIterator::CHILD_FIRST`

    0 => leaf-0-0-0-0
    1 => leaf-0-0-0-1
    0 => Array
    1 => leaf-0-0-0
    0 => Array
    0 => leaf-0-1-0-0
    1 => leaf-0-1-0-1
    0 => Array
    1 => leaf-0-1-0
    1 => Array
    2 => leaf-0-0
    0 => Array

        

</div>
