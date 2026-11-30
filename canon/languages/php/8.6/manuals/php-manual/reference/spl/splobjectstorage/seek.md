<!-- Source: PHP Documentation, php/doc-en, reference/spl/splobjectstorage/seek.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplObjectStorage::seek

Seeks iterator to a position

# Description

    void SplObjectStorage::seek(int $offset)

Seeks to a given position in the iterator.

# Parameters

`offset`  
The position to seek to.

# Return Values

# Errors/Exceptions

Throws an `OutOfBoundsException` if the `offset` is not seekable.

# Examples

<div id="splobjectstorage.seek.example.basic" class="example">

<div class="title">

SplObjectStorage::seek example

</div>

Seeks to item position 2 in the iterator.

```
<?php
class Test {
    public function __construct(public string $marker) {}
}

$a = new Test("a");
$b = new Test("b");
$c = new Test("c");

$storage = new SplObjectStorage();
$storage[$a] = "first";
$storage[$b] = "second";
$storage[$c] = "third";

$storage->seek(2);
var_dump($storage->key());
var_dump($storage->current());
?>

   
```

    int(2)
    object(Test)#3 (1) {
      ["marker"]=>
      string(1) "c"
    }

       

</div>

# See Also

SeekableIterator
