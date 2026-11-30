<!-- Source: PHP Documentation, php/doc-en, reference/event/eventlistener/seterrorcallback.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EventListener::setErrorCallback

Set event listener's error callback

# Description

    void EventListener::setErrorCallback(string $cb)

Set event listener's error callback

# Parameters

`cb`  
The error callback. Should match the following prototype:

    void callback([EventListener $listener = null], [mixed $data = null])

`listener`  
The `EventListener` object.

`data`  
User custom data attached to the callback.

# Return Values

# See Also

EventListener::setCallback
