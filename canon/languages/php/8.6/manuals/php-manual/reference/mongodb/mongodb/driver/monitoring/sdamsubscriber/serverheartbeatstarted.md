<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/monitoring/sdamsubscriber/serverheartbeatstarted.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\Monitoring\SDAMSubscriber::serverHeartbeatStarted

Notification method for a started server heartbeat

# Description

    void MongoDB\Driver\Monitoring\SDAMSubscriber::serverHeartbeatStarted(MongoDB\Driver\Monitoring\ServerHeartbeatStartedEvent $event)

If the subscriber is registered, this method is called when a server heartbeat (i.e. [hello](https://www.mongodb.com/docs/manual/reference/command/hello/) command issued through [server monitoring](https://github.com/mongodb/specifications/blob/master/source/server-discovery-and-monitoring/server-discovery-and-monitoring.md)) is sent to the server.

# Parameters

`event` (`MongoDB\Driver\Monitoring\ServerHeartbeatStartedEvent`)  
An event object encapsulating information about the started server heartbeat.

# Return Values

# Errors/Exceptions

# See Also

MongoDB\Driver\Monitoring\ServerHeartbeatStartedEvent

MongoDB\Driver\Monitoring\addSubscriber

MongoDB\Driver\Manager::addSubscriber
