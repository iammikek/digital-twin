<!-- Source: PHP Documentation, php/doc-en, reference/quickhash/quickhashinthash.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

This class wraps around a hash containing integer numbers, where the values are also integer numbers. Hashes are also available as implementation of the ArrayAccess interface.

</div>

<div data-wrapper="1" role="class">

Hashes can also be iterated over with [`foreach`](#control-structures.foreach) as the Iterator interface is implemented as well. The order of which elements are returned in is not guaranteed.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

QuickHashIntHash

</div>

<div data-wrapper="1" role="class">

QuickHashIntHash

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

QuickHashIntHash::CHECK_FOR_DUPES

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

QuickHashIntHash::DO_NOT_USE_ZEND_ALLOC

</div>

<div data-wrapper="1" role="class">

2

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

QuickHashIntHash::HASHER_NO_HASH

</div>

<div data-wrapper="1" role="class">

256

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

QuickHashIntHash::HASHER_JENKINS1

</div>

<div data-wrapper="1" role="class">

512

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

QuickHashIntHash::HASHER_JENKINS2

</div>

<div data-wrapper="1" role="class">

1024

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Predefined Constants

<div data-wrapper="1" role="class">

`QuickHashIntHash::CHECK_FOR_DUPES`  
If enabled, adding duplicate elements to a set (through either QuickHashIntHash::add or QuickHashIntHash::loadFromFile) will result in those elements to be dropped from the set. This will take up extra time, so only used when it is required.

`QuickHashIntHash::DO_NOT_USE_ZEND_ALLOC`  
Disables the use of PHP's internal memory manager for internal set structures. With this option enabled, internal allocations will not count towards the [memory_limit](#ini.memory-limit) settings.

`QuickHashIntHash::HASHER_NO_HASH`  
Selects to not use a hashing function, but merely use a modulo to find the bucket list index. This is not faster than normal hashing, and gives more collisions.

`QuickHashIntHash::HASHER_JENKINS1`  
This is the default hashing function to turn the integer hashes into bucket list indexes.

`QuickHashIntHash::HASHER_JENKINS2`  
Selects a variant hashing algorithm.

</div>
