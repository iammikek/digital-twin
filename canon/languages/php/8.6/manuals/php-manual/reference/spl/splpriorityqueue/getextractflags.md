<!-- Source: PHP Documentation, php/doc-en, reference/spl/splpriorityqueue/getextractflags.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplPriorityQueue::getExtractFlags

Get the flags of extraction

# Description

    int SplPriorityQueue::getExtractFlags()

Gets the flags that define what is extracted by SplPriorityQueue::current, SplPriorityQueue::top and SplPriorityQueue::extract.

# Parameters

# Return Values

Returns the flags of extraction, which is one of the following:

- `SplPriorityQueue::EXTR_DATA` (0x00000001): Extract the data

- `SplPriorityQueue::EXTR_PRIORITY` (0x00000002): Extract the priority

- `SplPriorityQueue::EXTR_BOTH` (0x00000003): Extract an array containing both

The default is `SplPriorityQueue::EXTR_DATA`.

# See Also

SplPriorityQueue::setExtractFlags

SplPriorityQueue::current

SplPriorityQueue::top

SplPriorityQueue::extract
