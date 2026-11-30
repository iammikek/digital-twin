<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/functions/driver/monitoring/removesubscriber.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\Monitoring\removeSubscriber

Unregisters a monitoring event subscriber globally

# Description

    void MongoDB\Driver\Monitoring\removeSubscriber(MongoDB\Driver\Monitoring\Subscriber $subscriber)

Unregisters a monitoring event subscriber globally.

> [!NOTE]
> If `subscriber` is not already registered globally, this function is a no-op.

# Parameters

`subscriber` (`MongoDB\Driver\Monitoring\Subscriber`)  
A monitoring event subscriber to unregister globally.

# Return Values

# Errors/Exceptions

# See Also

MongoDB\Driver\Monitoring\addSubscriber

MongoDB\Driver\Monitoring\Subscriber

MongoDB\Driver\Monitoring\CommandSubscriber

MongoDB\Driver\Manager::removeSubscriber
