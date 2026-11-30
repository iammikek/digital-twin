<!-- Source: PHP Documentation, php/doc-en, reference/intl/intliterator.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

This class represents iterator objects throughout the intl extension whenever the iterator cannot be identified with any other object provided by the extension. The distinct iterator object used internally by the [`foreach` construct](#control-structures.foreach) can only be obtained (in the relevant part here) from objects, so objects of this class serve the purpose of providing the hook through which this internal object can be obtained. As a convenience, this class also implements the `Iterator` interface, allowing the collection of values to be navigated using the methods defined in that interface. Both these methods and the internal iterator objects provided to `foreach` are backed by the same state (e.g. the position of the iterator and its current value).

</div>

<div data-wrapper="1" role="class">

Subclasses may provide richer functionality.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

IntlIterator

</div>

<div data-wrapper="1" role="class">

implements

</div>

<div data-wrapper="1" role="class">

Iterator

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>
