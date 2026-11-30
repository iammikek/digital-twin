<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/monitoring/sdamsubscriber/serverheartbeatfailed.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\Monitoring\SDAMSubscriber::serverHeartbeatFailed

Notification method for a failed server heartbeat

# Description

    void MongoDB\Driver\Monitoring\SDAMSubscriber::serverHeartbeatFailed(MongoDB\Driver\Monitoring\ServerHeartbeatFailedEvent $event)

If the subscriber is registered, this method is called when a server heartbeat (i.e. [hello](https://www.mongodb.com/docs/manual/reference/command/hello/) command issued through [server monitoring](https://github.com/mongodb/specifications/blob/master/source/server-discovery-and-monitoring/server-discovery-and-monitoring.md)) fails.

# Parameters

`event` (`MongoDB\Driver\Monitoring\ServerHeartbeatFailedEvent`)  
An event object encapsulating information about the failed server heartbeat.

# Return Values

# Errors/Exceptions

# See Also

MongoDB\Driver\Monitoring\ServerHeartbeatFailedEvent

MongoDB\Driver\Monitoring\addSubscriber

MongoDB\Driver\Manager::addSubscriber
