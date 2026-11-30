<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/monitoring/sdamsubscriber/serveropening.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\Monitoring\SDAMSubscriber::serverOpening

Notification method for opening a server

# Description

    void MongoDB\Driver\Monitoring\SDAMSubscriber::serverOpening(MongoDB\Driver\Monitoring\ServerOpeningEvent $event)

If the subscriber is registered, this method is called when a new server is added to the topology.

# Parameters

`event` (`MongoDB\Driver\Monitoring\ServerOpeningEvent`)  
An event object encapsulating information about the opened server.

# Return Values

# Errors/Exceptions

# See Also

MongoDB\Driver\Monitoring\ServerOpeningEvent

MongoDB\Driver\Monitoring\addSubscriber

MongoDB\Driver\Manager::addSubscriber
