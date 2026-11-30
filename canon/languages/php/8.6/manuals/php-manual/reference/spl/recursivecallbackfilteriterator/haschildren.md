<!-- Source: PHP Documentation, php/doc-en, reference/spl/recursivecallbackfilteriterator/haschildren.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

RecursiveCallbackFilterIterator::hasChildren

Check whether the inner iterator's current element has children

# Description

    bool RecursiveCallbackFilterIterator::hasChildren()

Returns `true` if the current element has children, `false` otherwise.

# Parameters

# Return Values

Returns `true` if the current element has children, `false` otherwise.

# Examples

<div id="recursivecallbackfilteriterator.haschildren.examples.basic" class="example">

<div class="title">

RecursiveCallbackFilterIterator::hasChildren basic usage

</div>

```
<?php

$dir = new RecursiveDirectoryIterator(__DIR__);

// Recursively iterate over XML files
$files = new RecursiveCallbackFilterIterator($dir, function ($current, $key, $iterator) {
    // Allow recursion into directories
    if ($iterator->hasChildren()) {
        return TRUE;
    }
    // Check for XML file
    if (!strcasecmp($current->getExtension(), 'xml')) {
        return TRUE;
    }
    return FALSE;
});

?>

    
```

</div>

# See Also

[RecursiveCallbackFilterIterator Examples](#recursivecallbackfilteriterator.examples), RecursiveCallbackFilterIterator::\_\_construct, RecursiveCallbackFilterIterator::getChildren
