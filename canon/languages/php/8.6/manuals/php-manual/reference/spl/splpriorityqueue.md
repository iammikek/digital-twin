<!-- Source: PHP Documentation, php/doc-en, reference/spl/splpriorityqueue.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

The SplPriorityQueue class provides the main functionalities of a prioritized queue, implemented using a max heap.

</div>

> [!NOTE]
> The order of elements with identical priority is *undefined*. It may differ from the order in which they have been inserted.

# Class synopsis

<div data-wrapper="1" role="class">

SplPriorityQueue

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

SplPriorityQueue::EXTR_BOTH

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

SplPriorityQueue::EXTR_PRIORITY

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

SplPriorityQueue::EXTR_DATA

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Predefined Constants

<div data-wrapper="1" role="class">

`SplPriorityQueue::EXTR_BOTH`  

`SplPriorityQueue::EXTR_PRIORITY`  

`SplPriorityQueue::EXTR_DATA`  

</div>

# Changelog

| Version | Description |
|---------|-------------|
