<!-- Source: PHP Documentation, php/doc-en, reference/spl/limititerator/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

LimitIterator::\_\_construct

Construct a LimitIterator

# Description

<div data-wrapper="1" role="LimitIterator">

public

</div>

<div data-wrapper="1" role="LimitIterator">

LimitIterator::\_\_construct

</div>

<div data-wrapper="1" role="LimitIterator">

Iterator

</div>

<div data-wrapper="1" role="LimitIterator">

iterator

</div>

<div data-wrapper="1" role="LimitIterator">

int

</div>

<div data-wrapper="1" role="LimitIterator">

offset

</div>

<div data-wrapper="1" role="LimitIterator">

0

</div>

<div data-wrapper="1" role="LimitIterator">

int

</div>

<div data-wrapper="1" role="LimitIterator">

limit

</div>

<div data-wrapper="1" role="LimitIterator">

-1

</div>

Constructs a new `LimitIterator` from an `iterator` with a given starting `offset` and maximum `limit`.

# Parameters

`iterator`  
The `Iterator` to limit.

`offset`  
Optional offset of the limit.

`limit`  
Optional count of the limit.

# Errors/Exceptions

Throws a `ValueError` if the `offset` is less than `0` or the `limit` is less than `-1`.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | Now throws a `ValueError` if `offset` is less than `0`; previously it threw a `RuntimeException`. |
| 8.0.0 | Now throws a `ValueError` if `limit` is less than `-1`; previously it threw a `RuntimeException`. |

# Examples

<div class="example">

<div class="title">

`LimitIterator::__construct` example

</div>

```
<?php
$ait = new ArrayIterator(array('a', 'b', 'c', 'd', 'e'));
$lit = new LimitIterator($ait, 1, 3);
foreach ($lit as $value) {
    echo $value . "\n";
}
?>

    
```

    b
    c
    d

        

</div>

# See Also

[LimitIterator examples](#limititerator.examples)
