<!-- Source: PHP Documentation, php/doc-en, reference/spl/recursivecallbackfilteriterator.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

# Class synopsis

<div data-wrapper="1" role="class">

RecursiveCallbackFilterIterator

</div>

<div data-wrapper="1" role="class">

extends

</div>

<div data-wrapper="1" role="class">

CallbackFilterIterator

</div>

<div data-wrapper="1" role="class">

implements

</div>

<div data-wrapper="1" role="class">

RecursiveIterator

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

<div id="recursivecallbackfilteriterator.examples.args" class="example" role="class">

<div class="title">

Available callback arguments

</div>

```
<?php

/**
 * Callback for RecursiveCallbackFilterIterator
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

Filtering a recursive iterator generally involves two conditions. The first is that, to allow recursion, the callback function should return `true` if the current iterator item has children. The second is the normal filter condition, such as a file size or extension check as in the example below.

</div>

<div id="recursivecallbackfilteriterator.examples.basic" class="example" role="class">

<div class="title">

Recursive callback basic example

</div>

```
<?php

$dir = new RecursiveDirectoryIterator(__DIR__);

// Filter large files ( > 100MB)
$files = new RecursiveCallbackFilterIterator($dir, function ($current, $key, $iterator) {
    // Allow recursion
    if ($iterator->hasChildren()) {
        return TRUE;
    }
    // Check for large file
    if ($current->isFile() && $current->getSize() > 104857600) {
        return TRUE;
    }
    return FALSE;
});
 
foreach (new RecursiveIteratorIterator($files) as $file) {
    echo $file->getPathname() . PHP_EOL;
}

?>

    
```

</div>
