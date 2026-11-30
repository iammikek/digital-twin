<!-- Source: PHP Documentation, php/doc-en, reference/inotify/functions/inotify-queue-len.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

inotify_queue_len

Return a number upper than zero if there are pending events

# Description

    int inotify_queue_len(resource $inotify_instance)

This function allows to know if `inotify_read` will block or not. If a number upper than zero is returned, there are pending events and `inotify_read` will not block.

# Parameters

`inotify_instance`  

# Return Values

Returns a number upper than zero if there are pending events.

# See Also

inotify_init

stream_select

stream_set_blocking
