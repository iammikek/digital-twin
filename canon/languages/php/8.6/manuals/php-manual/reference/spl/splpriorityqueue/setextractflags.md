<!-- Source: PHP Documentation, php/doc-en, reference/spl/splpriorityqueue/setextractflags.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplPriorityQueue::setExtractFlags

Sets the mode of extraction

# Description

    int SplPriorityQueue::setExtractFlags(int $flags)

# Parameters

`flags`  
Defines what is extracted by SplPriorityQueue::current, SplPriorityQueue::top and SplPriorityQueue::extract.

- `SplPriorityQueue::EXTR_DATA` (0x00000001): Extract the data

- `SplPriorityQueue::EXTR_PRIORITY` (0x00000002): Extract the priority

- `SplPriorityQueue::EXTR_BOTH` (0x00000003): Extract an array containing both

The default mode is `SplPriorityQueue::EXTR_DATA`.

# Return Values

Returns the flags of extraction.

# See Also

SplPriorityQueue::getExtractFlags

SplPriorityQueue::current

SplPriorityQueue::top

SplPriorityQueue::extract
