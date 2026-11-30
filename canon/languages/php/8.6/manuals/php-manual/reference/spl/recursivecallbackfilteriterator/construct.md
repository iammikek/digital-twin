<!-- Source: PHP Documentation, php/doc-en, reference/spl/recursivecallbackfilteriterator/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

RecursiveCallbackFilterIterator::\_\_construct

Create a RecursiveCallbackFilterIterator from a RecursiveIterator

# Description

<div data-wrapper="1" role="RecursiveCallbackFilterIterator">

public

</div>

<div data-wrapper="1" role="RecursiveCallbackFilterIterator">

RecursiveCallbackFilterIterator::\_\_construct

</div>

<div data-wrapper="1" role="RecursiveCallbackFilterIterator">

RecursiveIterator

</div>

<div data-wrapper="1" role="RecursiveCallbackFilterIterator">

iterator

</div>

<div data-wrapper="1" role="RecursiveCallbackFilterIterator">

callable

</div>

<div data-wrapper="1" role="RecursiveCallbackFilterIterator">

callback

</div>

Creates a filtered iterator from a RecursiveIterator using the `callback` to determine which items are accepted or rejected.

# Parameters

`iterator`  
The recursive iterator to be filtered.

`callback`  
The callback, which should return `true` to accept the current item or `false` otherwise. See [Examples](#recursivecallbackfilteriterator.examples).

May be any valid `callable` value.

# See Also

[RecursiveCallbackFilterIterator Examples](#recursivecallbackfilteriterator.examples), RecursiveCallbackFilterIterator::getChildren, RecursiveCallbackFilterIterator::hasChildren
