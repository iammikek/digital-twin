<!-- Source: PHP Documentation, php/doc-en, reference/spl/spldoublylinkedlist/setiteratormode.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplDoublyLinkedList::setIteratorMode

Sets the mode of iteration

# Description

    int SplDoublyLinkedList::setIteratorMode(int $mode)

# Parameters

`mode`  
There are two orthogonal sets of modes that can be set:

- The direction of the iteration (either one or the other):

  - `SplDoublyLinkedList::IT_MODE_LIFO` (Stack style)

  - `SplDoublyLinkedList::IT_MODE_FIFO` (Queue style)

- The behavior of the iterator (either one or the other):

  - `SplDoublyLinkedList::IT_MODE_DELETE` (Elements are deleted by the iterator)

  - `SplDoublyLinkedList::IT_MODE_KEEP` (Elements are traversed by the iterator)

The default mode is: `SplDoublyLinkedList::IT_MODE_FIFO` \| `SplDoublyLinkedList::IT_MODE_KEEP`

> [!WARNING]
> The direction of iteration can not be changed for `SplStack` and `SplQueue` classes, it is always `SplDoublyLinkedList::IT_MODE_FIFO`. Trying to modify it will result in a `RuntimeException` being thrown.

# Return Values

Returns the different modes and flags that affect the iteration.
