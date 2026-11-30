<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/monitoring/commandsubscriber/commandfailed.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\Monitoring\CommandSubscriber::commandFailed

Notification method for a failed command

# Description

    void MongoDB\Driver\Monitoring\CommandSubscriber::commandFailed(MongoDB\Driver\Monitoring\CommandFailedEvent $event)

If the subscriber is registered, this method is called when a command fails.

# Parameters

`event` (`MongoDB\Driver\Monitoring\CommandFailedEvent`)  
An event object encapsulating information about the failed command.

# Return Values

# Errors/Exceptions

# See Also

MongoDB\Driver\Monitoring\CommandFailedEvent

MongoDB\Driver\Monitoring\addSubscriber

MongoDB\Driver\Manager::addSubscriber
