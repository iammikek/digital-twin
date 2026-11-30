<!-- Source: PHP Documentation, php/doc-en, reference/zookeeper/zookeeper/setlogstream.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Zookeeper::setLogStream

Sets the stream to be used by the library for logging

# Description

    bool Zookeeper::setLogStream(resource $stream)

The zookeeper library uses stderr as its default log stream. Application must make sure the stream is writable. Passing in NULL resets the stream to its default value (stderr).

# Parameters

`stream`  
The stream to be used by the library for logging.

# Return Values

# Errors/Exceptions

This method emits PHP error/warning when parameters count or types are wrong or operation fails.

> [!CAUTION]
> Since version 0.3.0, this method emits `ZookeeperException` and its derivatives.

# See Also

Zookeeper::setDebugLevel

ZookeeperException
