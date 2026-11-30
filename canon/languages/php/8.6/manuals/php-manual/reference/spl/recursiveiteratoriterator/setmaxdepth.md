<!-- Source: PHP Documentation, php/doc-en, reference/spl/recursiveiteratoriterator/setmaxdepth.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

RecursiveIteratorIterator::setMaxDepth

Set max depth

# Description

    void RecursiveIteratorIterator::setMaxDepth([int $maxDepth = -1])

Set the maximum allowed depth.

# Parameters

`maxDepth`  
The maximum allowed depth. `-1` is used for any depth.

# Return Values

# Errors/Exceptions

Emits an `Exception` if `maxDepth` is less than `-1`.
