<!-- Source: PHP Documentation, php/doc-en, reference/spl/splpriorityqueue/insert.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplPriorityQueue::insert

Inserts an element in the queue by sifting it up

# Description

    true SplPriorityQueue::insert(mixed $value, mixed $priority)

Insert `value` with the priority `priority` in the queue.

# Parameters

`value`  
The value to insert.

`priority`  
The associated priority.

# Return Values

# Changelog

| Version | Description                                                    |
|---------|----------------------------------------------------------------|
| 8.4.0   | SplPriorityQueue::insert now has a tentative return of `true`. |
