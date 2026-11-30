<!-- Source: PHP Documentation, php/doc-en, reference/spl/recursivetreeiterator/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

RecursiveTreeIterator::\_\_construct

Construct a RecursiveTreeIterator

# Description

<div data-wrapper="1" role="RecursiveTreeIterator">

public

</div>

<div data-wrapper="1" role="RecursiveTreeIterator">

RecursiveTreeIterator::\_\_construct

</div>

<div data-wrapper="1" role="RecursiveTreeIterator">

RecursiveIterator

</div>

<div data-wrapper="1" role="RecursiveTreeIterator">

IteratorAggregate

</div>

<div data-wrapper="1" role="RecursiveTreeIterator">

iterator

</div>

<div data-wrapper="1" role="RecursiveTreeIterator">

int

</div>

<div data-wrapper="1" role="RecursiveTreeIterator">

flags

</div>

<div data-wrapper="1" role="RecursiveTreeIterator">

RecursiveTreeIterator::BYPASS_KEY

</div>

<div data-wrapper="1" role="RecursiveTreeIterator">

int

</div>

<div data-wrapper="1" role="RecursiveTreeIterator">

cachingIteratorFlags

</div>

<div data-wrapper="1" role="RecursiveTreeIterator">

CachingIterator::CATCH_GET_CHILD

</div>

<div data-wrapper="1" role="RecursiveTreeIterator">

int

</div>

<div data-wrapper="1" role="RecursiveTreeIterator">

mode

</div>

<div data-wrapper="1" role="RecursiveTreeIterator">

RecursiveTreeIterator::SELF_FIRST

</div>

Constructs a new `RecursiveTreeIterator` from the supplied recursive iterator.

# Parameters

`iterator`  
The `RecursiveIterator` or `IteratorAggregate` to iterate over.

`flags`  
Flags may be provided which will affect the behavior of some methods. A list of the flags can found under [RecursiveTreeIterator predefined constants](#recursivetreeiterator.constants).

`caching_it_flags`  
Flags to affect the behavior of the `RecursiveCachingIterator` used internally.

`mode`  
Flags to affect the behavior of the `RecursiveIteratorIterator` used internally.
