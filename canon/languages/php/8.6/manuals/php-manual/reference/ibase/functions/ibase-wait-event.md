<!-- Source: PHP Documentation, php/doc-en, reference/ibase/functions/ibase-wait-event.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ibase_wait_event

Wait for an event to be posted by the database

# Description

    string ibase_wait_event(string $event_name, string $event_names)

    string ibase_wait_event(resource $connection, string $event_name, string $event_names)

This function suspends execution of the script until one of the specified events is posted by the database. The name of the event that was posted is returned. This function accepts up to 15 event arguments.

# Parameters

`event_name`  
The event name.

`event_names`  

# Return Values

Returns the name of the event that was posted.

# See Also

ibase_set_event_handler

ibase_free_event_handler
