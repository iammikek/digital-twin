<!-- Source: PHP Documentation, php/doc-en, reference/zookeeper/zookeeper/setwatcher.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Zookeeper::setWatcher

Set a watcher function

# Description

    bool Zookeeper::setWatcher(callable $watcher_cb)

# Parameters

`watcher_cb`  
A watch will be set at the server to notify the client if the node changes.

# Return Values

# Errors/Exceptions

This method emits PHP error/warning when parameters count or types are wrong or fail to set watcher.

> [!CAUTION]
> Since version 0.3.0, this method emits `ZookeeperException` and its derivatives.

# See Also

Zookeeper::exists

Zookeeper::get

ZookeeperException
