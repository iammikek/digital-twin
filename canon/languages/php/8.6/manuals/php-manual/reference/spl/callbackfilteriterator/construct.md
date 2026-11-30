<!-- Source: PHP Documentation, php/doc-en, reference/spl/callbackfilteriterator/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

CallbackFilterIterator::\_\_construct

Create a filtered iterator from another iterator

# Description

<div data-wrapper="1" role="CallbackFilterIterator">

public

</div>

<div data-wrapper="1" role="CallbackFilterIterator">

CallbackFilterIterator::\_\_construct

</div>

<div data-wrapper="1" role="CallbackFilterIterator">

Iterator

</div>

<div data-wrapper="1" role="CallbackFilterIterator">

iterator

</div>

<div data-wrapper="1" role="CallbackFilterIterator">

callable

</div>

<div data-wrapper="1" role="CallbackFilterIterator">

callback

</div>

Creates a filtered iterator using the `callback` to determine which items are accepted or rejected.

# Parameters

`iterator`  
The iterator to be filtered.

`callback`  
The callback, which should return `true` to accept the current item or `false` otherwise. See [Examples](#callbackfilteriterator.examples).

May be any valid `callable` value.

# See Also

[CallbackFilterIterator Examples](#callbackfilteriterator.examples), CallbackFilterIterator::accept
