<!-- Source: PHP Documentation, php/doc-en, reference/spl/callbackfilteriterator.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

# Class synopsis

<div data-wrapper="1" role="class">

CallbackFilterIterator

</div>

<div data-wrapper="1" role="class">

extends

</div>

<div data-wrapper="1" role="class">

FilterIterator

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

<div role="class" data-wrapper="1" role="comment">

Inherited methods

</div>

# Examples

<div data-wrapper="1" role="class">

The callback should accept up to three arguments: the current item, the current key and the iterator, respectively.

</div>

<div id="callbackfilteriterator.examples.args" class="example" role="class">

<div class="title">

Available callback arguments

</div>

```
<?php

/**
 * Callback for CallbackFilterIterator
 *
 * @param $current   Current item's value
 * @param $key       Current item's key
 * @param $iterator  Iterator being filtered
 * @return boolean   TRUE to accept the current item, FALSE otherwise
 */
function my_callback($current, $key, $iterator) {
    // Your filtering code here
}

?>

    
```

</div>

<div data-wrapper="1" role="class">

Any `callable` may be used; such as a string containing a function name, an array for a method, or an anonymous function.

</div>

<div id="callbackfilteriterator.examples.basic" class="example" role="class">

<div class="title">

Callback basic examples

</div>

```
<?php

$dir = new FilesystemIterator(__DIR__);

// Filter large files ( > 100MB)
function is_large_file($current) {
    return $current->isFile() && $current->getSize() > 104857600;
}
$large_files = new CallbackFilterIterator($dir, 'is_large_file');

// Filter directories
$files = new CallbackFilterIterator($dir, function ($current, $key, $iterator) {
    return $current->isDir() && ! $iterator->isDot();
});

?>

    
```

</div>
