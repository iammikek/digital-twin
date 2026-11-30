<!-- Source: PHP Documentation, php/doc-en, reference/spl/iteratoriterator.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

This iterator wrapper allows the conversion of anything that is [Traversable](#class.traversable) into an Iterator. It is important to understand that most classes that do not implement Iterators have reasons as most likely they do not allow the full Iterator feature set. If so, techniques should be provided to prevent misuse, otherwise expect exceptions or fatal errors.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

IteratorIterator

</div>

<div data-wrapper="1" role="class">

implements

</div>

<div data-wrapper="1" role="class">

OuterIterator

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Notes

> [!NOTE]
> This class permits access to methods of the inner iterator via the \_\_call magic method.
