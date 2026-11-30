<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds.priorityqueue.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

A PriorityQueue is very similar to a Queue. Values are pushed into the queue with an assigned priority, and the value with the highest priority will always be at the front of the queue.

</div>

<div data-wrapper="1" role="class">

Implemented using a max heap.

</div>

> [!NOTE]
> "First in, first out" ordering is preserved for values with the same priority.

> [!NOTE]
> Iterating over a PriorityQueue is destructive, equivalent to successive pop operations until the queue is empty.

# Class synopsis

<div data-wrapper="1" role="class">

Ds\PriorityQueue

</div>

<div data-wrapper="1" role="class">

Ds\PriorityQueue

</div>

<div data-wrapper="1" role="class">

Ds\Collection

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

Ds\PriorityQueue::MIN_CAPACITY

</div>

<div data-wrapper="1" role="class">

8

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Predefined Constants

<div data-wrapper="1" role="class">

`Ds\PriorityQueue::MIN_CAPACITY`  

</div>
