<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/monitoring/logsubscriber/log.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\Monitoring\LogSubscriber::log

Notification method for a log message

# Description

    void MongoDB\Driver\Monitoring\LogSubscriber::log(int $level, string $domain, string $message)

If the subscriber is registered, this method is called for each logged message.

# Parameters

`level`  
The severity level. This will be one of the [interface constants](#mongodb-driver-monitoring-logsubscriber.constants).

`domain`  
The name of the driver component that emitted the log message.

`message`  
The log message.

# Return Values

# Errors/Exceptions

# See Also

MongoDB\Driver\Monitoring\addSubscriber
