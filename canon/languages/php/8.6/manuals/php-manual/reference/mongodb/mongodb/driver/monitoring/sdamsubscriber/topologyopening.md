<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/monitoring/sdamsubscriber/topologyopening.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\Monitoring\SDAMSubscriber::topologyOpening

Notification method for opening the topology

# Description

    void MongoDB\Driver\Monitoring\SDAMSubscriber::topologyOpening(MongoDB\Driver\Monitoring\TopologyOpeningEvent $event)

If the subscriber is registered, this method is called when the topology is opened.

> [!NOTE]
> Due to the driver's [connection handling and persistence](#mongodb.connection-handling) behavior, this event may not be observed if a `MongoDB\Driver\Manager` uses a previously persisted [libmongoc](https://github.com/mongodb/mongo-c-driver) client.

# Parameters

`event` (`MongoDB\Driver\Monitoring\TopologyOpeningEvent`)  
An event object encapsulating information about the opened topology.

# Return Values

# Errors/Exceptions

# See Also

MongoDB\Driver\Monitoring\TopologyOpeningEvent

MongoDB\Driver\Monitoring\addSubscriber

MongoDB\Driver\Manager::addSubscriber
