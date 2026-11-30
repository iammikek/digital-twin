<!-- Source: PHP Documentation, php/doc-en, reference/quickhash/quickhashstringinthash.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

This class wraps around a hash containing strings, where the values are integer numbers. Hashes are also available as implementation of the ArrayAccess interface.

</div>

<div data-wrapper="1" role="class">

Hashes can also be iterated over with [`foreach`](#control-structures.foreach) as the Iterator interface is implemented as well. The order of which elements are returned in is not guaranteed.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

QuickHashStringIntHash

</div>

<div data-wrapper="1" role="class">

QuickHashStringIntHash

</div>

<div role="class" data-wrapper="1" role="comment">

Constants

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

QuickHashStringIntHash::CHECK_FOR_DUPES

</div>

<div data-wrapper="1" role="class">

1

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

QuickHashStringIntHash::DO_NOT_USE_ZEND_ALLOC

</div>

<div data-wrapper="1" role="class">

2

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Predefined Constants

<div data-wrapper="1" role="class">

`QuickHashStringIntHash::CHECK_FOR_DUPES`  
If enabled, adding duplicate elements to a set (through either QuickHashStringIntHash::add or QuickHashStringIntHash::loadFromFile) will result in those elements to be dropped from the set. This will take up extra time, so only used when it is required.

`QuickHashStringIntHash::DO_NOT_USE_ZEND_ALLOC`  
Disables the use of PHP's internal memory manager for internal set structures. With this option enabled, internal allocations will not count towards the [memory_limit](#ini.memory-limit) settings.

</div>
