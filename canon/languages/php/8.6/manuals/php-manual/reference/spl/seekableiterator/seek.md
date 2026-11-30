<!-- Source: PHP Documentation, php/doc-en, reference/spl/seekableiterator/seek.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SeekableIterator::seek

Seeks to a position

# Description

    void SeekableIterator::seek(int $offset)

Seeks to a given position in the iterator.

# Parameters

`offset`  
The position to seek to.

# Return Values

# Errors/Exceptions

Implementations should throw an `OutOfBoundsException` if the `offset` is not seekable.

# Examples

<div class="example">

<div class="title">

SeekableIterator::seek example

</div>

Seek to the item at position 3 in the iterator (`ArrayIterator` implements `SeekableIterator`).

```
<?php
$array = array("apple", "banana", "cherry", "damson", "elderberry");
$iterator = new ArrayIterator($array);
$iterator->seek(3);
echo $iterator->current();
?>

    
```

    damson

        

</div>

# See Also

`SeekableIterator`, `Iterator`
