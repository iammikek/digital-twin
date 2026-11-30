<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/monitoring/commandsubscriber/commandsucceeded.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\Monitoring\CommandSubscriber::commandSucceeded

Notification method for a successful command

# Description

    void MongoDB\Driver\Monitoring\CommandSubscriber::commandSucceeded(MongoDB\Driver\Monitoring\CommandSucceededEvent $event)

If the subscriber is registered, this method is called when a command succeeds.

# Parameters

`event` (`MongoDB\Driver\Monitoring\CommandSucceededEvent`)  
An event object encapsulating information about the successful command.

# Return Values

# Errors/Exceptions

# See Also

MongoDB\Driver\Monitoring\CommandSucceededEvent

MongoDB\Driver\Monitoring\addSubscriber

MongoDB\Driver\Manager::addSubscriber
