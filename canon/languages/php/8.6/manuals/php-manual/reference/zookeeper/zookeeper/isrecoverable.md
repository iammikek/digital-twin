<!-- Source: PHP Documentation, php/doc-en, reference/zookeeper/zookeeper/isrecoverable.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Zookeeper::isRecoverable

Checks if the current zookeeper connection state can be recovered

# Description

    bool Zookeeper::isRecoverable()

The application must close the handle and try to reconnect.

# Parameters

# Return Values

Returns true/false on success, and false on failure.

# Errors/Exceptions

This method emits PHP error/warning when operation fails.

> [!CAUTION]
> Since version 0.3.0, this method emits `ZookeeperException` and its derivatives.

# See Also

Zookeeper::\_\_construct

Zookeeper::connect

Zookeeper::getClientId

ZooKeeper States

ZookeeperException
