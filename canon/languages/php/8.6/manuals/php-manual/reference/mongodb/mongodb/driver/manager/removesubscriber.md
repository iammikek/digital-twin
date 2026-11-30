<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/manager/removesubscriber.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\Manager::removeSubscriber

Unregisters a monitoring event subscriber with this Manager

# Description

    void MongoDB\Driver\Manager::removeSubscriber(MongoDB\Driver\Monitoring\Subscriber $subscriber)

Unregisters a monitoring event subscriber with this Manager.

> [!NOTE]
> If `subscriber` is not already registered with this Manager, this function is a no-op.

# Parameters

`subscriber` (`MongoDB\Driver\Monitoring\Subscriber`)  
A monitoring event subscriber to unregister with this Manager.

# Return Values

# Errors/Exceptions

# See Also

MongoDB\Driver\Manager::addSubscriber

MongoDB\Driver\Monitoring\Subscriber

MongoDB\Driver\Monitoring\CommandSubscriber

MongoDB\Driver\Monitoring\removeSubscriber
