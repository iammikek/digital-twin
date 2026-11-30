<!-- Source: PHP Documentation, php/doc-en, reference/array/functions/prev.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

prev

Rewind the internal array pointer

# Description

    mixed prev(array $array)

Rewind the internal array pointer.

`prev` behaves just like `next`, except it rewinds the internal array pointer one place instead of advancing it.

# Parameters

`array`  
The input array.

# Return Values

Returns the array value in the previous place that's pointed to by the internal array pointer, or `false` if there are no more elements.

Once the internal array pointer has moved before the first element, it stays there until the array is modified: `next` cannot move it back. Use `reset` or `end` to reposition it.

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

Example use of `prev` and friends

</div>

```
<?php
$transport = array('foot', 'bike', 'car', 'plane');
echo $mode = current($transport), PHP_EOL; // $mode = 'foot';
echo $mode = next($transport), PHP_EOL;    // $mode = 'bike';
echo $mode = next($transport), PHP_EOL;    // $mode = 'car';
echo $mode = prev($transport), PHP_EOL;    // $mode = 'bike';
echo $mode = end($transport), PHP_EOL;     // $mode = 'plane';
?>

    
```

</div>

# Notes

> [!NOTE]
> The beginning of an array is indistinguishable from a `bool` `false` element. To make the distinction, check that the `key` of the `prev` element is not `null`.

# See Also

`current`, `end`, `next`, `reset`, `each`
