<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/monitoring/sdamsubscriber/topologyclosed.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\Monitoring\SDAMSubscriber::topologyClosed

Notification method for closing the topology

# Description

    void MongoDB\Driver\Monitoring\SDAMSubscriber::topologyClosed(MongoDB\Driver\Monitoring\TopologyClosedEvent $event)

If the subscriber is registered, this method is called when the topology is closed.

> [!NOTE]
> Due to the driver's [connection handling and persistence](#mongodb.connection-handling) behavior, this event can only be observed when a `MongoDB\Driver\Manager` is created with the `"disableClientPersistence"` driver option and freed before request shutdown (RSHUTDOWN).

# Parameters

`event` (`MongoDB\Driver\Monitoring\TopologyClosedEvent`)  
An event object encapsulating information about the closed topology.

# Return Values

# Errors/Exceptions

# See Also

MongoDB\Driver\Monitoring\TopologyClosedEvent

MongoDB\Driver\Monitoring\addSubscriber

MongoDB\Driver\Manager::addSubscriber
