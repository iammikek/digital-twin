<!-- Source: PHP Documentation, php/doc-en, reference/spl/functions/iterator-count.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

iterator_count

Count the elements in an iterator

# Description

    int iterator_count(Traversable $iterator)

Count the elements in an iterator. `iterator_count` is not guaranteed to retain the current position of the `iterator`.

# Parameters

`iterator`  
The iterator being counted.

# Return Values

The number of elements in `iterator`.

# Changelog

| Version | Description |
|----|----|
| 8.2.0 | The type of `iterator` has been widened from `Traversable` to `Traversablearray`. |

# Examples

<div class="example">

<div class="title">

`iterator_count` example

</div>

```
<?php
$iterator = new ArrayIterator(array('recipe'=>'pancakes', 'egg', 'milk', 'flour'));
var_dump(iterator_count($iterator));
?>

    
```

    int(4)

        

</div>

<div class="example">

<div class="title">

`iterator_count` modifies position

</div>

```
<?php
$iterator = new ArrayIterator(['one', 'two', 'three']);
var_dump($iterator->current());
var_dump(iterator_count($iterator));
var_dump($iterator->current());
?>

    
```

    string(3) "one"
    int(3)
    NULL

        

</div>

<div class="example">

<div class="title">

`iterator_count` in [`foreach`](#control-structures.foreach) loops

</div>

```
<?php
$iterator = new ArrayIterator(['one', 'two', 'three']);
foreach ($iterator as $key => $value) {
    echo "$key: $value (", iterator_count($iterator), ")\n";
}?>

    
```

    0: one (3)

        

</div>
