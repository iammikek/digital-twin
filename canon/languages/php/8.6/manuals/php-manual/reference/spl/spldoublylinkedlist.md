<!-- Source: PHP Documentation, php/doc-en, reference/spl/spldoublylinkedlist.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

The SplDoublyLinkedList class provides the main functionalities of a doubly linked list.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

SplDoublyLinkedList

</div>

<div data-wrapper="1" role="class">

implements

</div>

<div data-wrapper="1" role="class">

Iterator

</div>

<div data-wrapper="1" role="class">

Countable

</div>

<div data-wrapper="1" role="class">

ArrayAccess

</div>

<div data-wrapper="1" role="class">

Serializable

</div>

<div role="class" data-wrapper="1" role="comment">

Constants

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

SplDoublyLinkedList::IT_MODE_LIFO

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

SplDoublyLinkedList::IT_MODE_FIFO

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

SplDoublyLinkedList::IT_MODE_DELETE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

SplDoublyLinkedList::IT_MODE_KEEP

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Predefined Constants

## Iteration Direction

<div data-wrapper="1" role="class">

`SplDoublyLinkedList::IT_MODE_LIFO`  
The list will be iterated in a last in, first out order, like a stack.

`SplDoublyLinkedList::IT_MODE_FIFO`  
The list will be iterated in a first in, first out order, like a queue.

</div>

## Iteration Behavior

<div data-wrapper="1" role="class">

`SplDoublyLinkedList::IT_MODE_DELETE`  
Iteration will remove the iterated elements.

`SplDoublyLinkedList::IT_MODE_KEEP`  
Iteration will not remove the iterated elements.

</div>

# Changelog

| Version | Description |
|---------|-------------|
