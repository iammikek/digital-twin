<!-- Source: PHP Documentation, php/doc-en, reference/event/eventlistener/getsocketname.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EventListener::getSocketName

Retrieves the current address to which the listener's socket is bound

# Description

    bool EventListener::getSocketName(string $address, [mixed $port])

Retrieves the current address to which the listener's socket is bound.

# Parameters

`address`  
Output parameter. IP-address depending on the socket address family.

`port`  
Output parameter. The port the socket is bound to.

# Return Values
