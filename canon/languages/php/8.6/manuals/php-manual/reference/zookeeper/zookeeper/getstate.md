<!-- Source: PHP Documentation, php/doc-en, reference/zookeeper/zookeeper/getstate.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Zookeeper::getState

Get the state of the zookeeper connection

# Description

    int Zookeeper::getState()

# Parameters

# Return Values

Returns the state of zookeeper connection on success, and false on failure.

# Errors/Exceptions

This method emits PHP error/warning when it fails to get state of zookeeper connection.

> [!CAUTION]
> Since version 0.3.0, this method emits `ZookeeperException` and its derivatives.

# See Also

Zookeeper::\_\_construct

Zookeeper::connect

Zookeeper::getClientId

ZooKeeper States

ZookeeperException
