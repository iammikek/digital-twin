<!-- Source: PHP Documentation, php/doc-en, reference/event/eventbuffer/enablelocking.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EventBuffer::enableLocking

# Description

    void EventBuffer::enableLocking()

Enable locking on an `EventBuffer` so that it can safely be used by multiple threads at the same time. When locking is enabled, the lock will be held when callbacks are invoked. This could result in deadlock if you aren't careful. Plan accordingly!

# Parameters

# Return Values

# See Also

Evbuffers and Thread-safety
