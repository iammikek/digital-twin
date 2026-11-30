<!-- Source: PHP Documentation, php/doc-en, reference/ibase/functions/ibase-free-event-handler.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ibase_free_event_handler

Cancels a registered event handler

# Description

    bool ibase_free_event_handler(resource $event)

This function causes the registered event handler specified by `event` to be cancelled. The callback function will no longer be called for the events it was registered to handle.

# Parameters

`event`  
An event resource, created by `ibase_set_event_handler`.

# Return Values

# See Also

ibase_set_event_handler
