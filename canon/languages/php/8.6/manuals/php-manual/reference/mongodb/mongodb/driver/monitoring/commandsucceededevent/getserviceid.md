<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/monitoring/commandsucceededevent/getserviceid.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\Monitoring\CommandSucceededEvent::getServiceId

Returns the load balancer service ID for the command

# Description

    MongoDB\BSON\ObjectId MongoDB\Driver\Monitoring\CommandSucceededEvent::getServiceId()

When the driver is connected to a MongoDB cluster through a load balancer, the service ID corresponds to the `serviceId` field in the `hello` command response.

# Parameters

# Return Values

Returns the load balancer service ID, or `null` if the driver is not connected to a load balancer.

# Errors/Exceptions
