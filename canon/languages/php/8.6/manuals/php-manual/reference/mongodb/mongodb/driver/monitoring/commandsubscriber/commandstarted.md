<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/monitoring/commandsubscriber/commandstarted.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\Monitoring\CommandSubscriber::commandStarted

Notification method for a started command

# Description

    void MongoDB\Driver\Monitoring\CommandSubscriber::commandStarted(MongoDB\Driver\Monitoring\CommandStartedEvent $event)

If the subscriber is registered, this method is called when a command is sent to the server.

# Parameters

`event` (`MongoDB\Driver\Monitoring\CommandStartedEvent`)  
An event object encapsulating information about the started command.

# Return Values

# Errors/Exceptions

# See Also

MongoDB\Driver\Monitoring\CommandStartedEvent

MongoDB\Driver\Monitoring\addSubscriber

MongoDB\Driver\Manager::addSubscriber
