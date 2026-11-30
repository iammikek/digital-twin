<!-- Source: PHP Documentation, php/doc-en, reference/event/eventbuffer/lock.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EventBuffer::lock

Acquires a lock on buffer

# Description

    void EventBuffer::lock()

Acquires a lock on buffer. Can be used in pair with EventBuffer::unlock to make a set of operations atomic, i.e. thread-safe. Note, it is not needed to lock buffers for *individual* operations. When locking is enabled(see EventBuffer::enableLocking ), individual operations on event buffers are already atomic.

# Parameters

# Return Values

# See Also

EventBuffer::unlock
