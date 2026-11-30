<!-- Source: PHP Documentation, php/doc-en, reference/spl/arrayiterator/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ArrayIterator::\_\_construct

Construct an ArrayIterator

# Description

<div data-wrapper="1" role="ArrayIterator">

public

</div>

<div data-wrapper="1" role="ArrayIterator">

ArrayIterator::\_\_construct

</div>

<div data-wrapper="1" role="ArrayIterator">

array

</div>

<div data-wrapper="1" role="ArrayIterator">

object

</div>

<div data-wrapper="1" role="ArrayIterator">

array

</div>

<div data-wrapper="1" role="ArrayIterator">

\[\]

</div>

<div data-wrapper="1" role="ArrayIterator">

int

</div>

<div data-wrapper="1" role="ArrayIterator">

flags

</div>

<div data-wrapper="1" role="ArrayIterator">

0

</div>

Constructs an `ArrayIterator` `object`.

# Parameters

`array`  
The array or object to be iterated on. Passing an `object` is deprecated as of PHP 8.5.0.

`flags`  
Flags to control the behaviour of the `ArrayIterator` object. See ArrayIterator::setFlags.

# Errors/Exceptions

As of PHP 8.5.0, throws an InvalidArgumentException if `array` is an enum.

# Changelog

| Version | Description |
|----|----|
| 8.5.0 | Passing an enum as `array` now throws an InvalidArgumentException. |
| 8.5.0 | Passing an `object` as `array` is deprecated. |

# See Also

ArrayIterator::getArrayCopy

ArrayIterator::setFlags

ArrayObject::\_\_construct
