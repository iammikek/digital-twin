<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/monitoring/sdamsubscriber/serverchanged.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\Monitoring\SDAMSubscriber::serverChanged

Notification method for a server description change

# Description

    void MongoDB\Driver\Monitoring\SDAMSubscriber::serverChanged(MongoDB\Driver\Monitoring\ServerChangedEvent $event)

If the subscriber is registered, this method is called when a server's description changes. For example, a server's type changing from secondary to primary would cause its server description to change.

# Parameters

`event` (`MongoDB\Driver\Monitoring\ServerChangedEvent`)  
An event object encapsulating information about the changed server description.

# Return Values

# Errors/Exceptions

# See Also

MongoDB\Driver\Monitoring\ServerChangedEvent

MongoDB\Driver\Monitoring\addSubscriber

MongoDB\Driver\Manager::addSubscriber
