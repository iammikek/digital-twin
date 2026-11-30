<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/monitoring/sdamsubscriber/serverclosed.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\Monitoring\SDAMSubscriber::serverClosed

Notification method for closing a server

# Description

    void MongoDB\Driver\Monitoring\SDAMSubscriber::serverClosed(MongoDB\Driver\Monitoring\ServerClosedEvent $event)

If the subscriber is registered, this method is called when an existing server is removed from the topology.

# Parameters

`event` (`MongoDB\Driver\Monitoring\ServerClosedEvent`)  
An event object encapsulating information about the closed server.

# Return Values

# Errors/Exceptions

# See Also

MongoDB\Driver\Monitoring\ServerClosedEvent

MongoDB\Driver\Monitoring\addSubscriber

MongoDB\Driver\Manager::addSubscriber
