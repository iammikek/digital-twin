<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/monitoring/sdamsubscriber/serverheartbeatsucceeded.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\Monitoring\SDAMSubscriber::serverHeartbeatSucceeded

Notification method for a successful server heartbeat

# Description

    void MongoDB\Driver\Monitoring\SDAMSubscriber::serverHeartbeatSucceeded(MongoDB\Driver\Monitoring\ServerHeartbeatSucceededEvent $event)

If the subscriber is registered, this method is called when a server heartbeat (i.e. [hello](https://www.mongodb.com/docs/manual/reference/command/hello/) command issued through [server monitoring](https://github.com/mongodb/specifications/blob/master/source/server-discovery-and-monitoring/server-discovery-and-monitoring.md)) succeeds.

# Parameters

`event` (`MongoDB\Driver\Monitoring\ServerHeartbeatSucceededEvent`)  
An event object encapsulating information about the successful server heartbeat.

# Return Values

# Errors/Exceptions

# See Also

MongoDB\Driver\Monitoring\ServerHeartbeatSucceededEvent

MongoDB\Driver\Monitoring\addSubscriber

MongoDB\Driver\Manager::addSubscriber
