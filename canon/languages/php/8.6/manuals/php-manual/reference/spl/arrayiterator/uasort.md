<!-- Source: PHP Documentation, php/doc-en, reference/spl/arrayiterator/uasort.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ArrayIterator::uasort

Sort with a user-defined comparison function and maintain index association

# Description

    true ArrayIterator::uasort(callable $callback)

This method sorts the elements such that indices maintain their correlation with the values they are associated with, using a user-defined comparison function.

# Parameters

`callback`  

# Return Values

# Changelog

| Version | Description                      |
|---------|----------------------------------|
| 8.6.0   | This method has been deprecated. |

# See Also

ArrayIterator::asort, ArrayIterator::ksort, ArrayIterator::natcasesort, ArrayIterator::natsort, ArrayIterator::uksort, `uasort`
