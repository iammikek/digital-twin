<!-- Source: PHP Documentation, php/doc-en, reference/zookeeper/zookeeper/setdeterministicconnorder.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Zookeeper::setDeterministicConnOrder

Enable/disable quorum endpoint order randomization

# Description

    bool Zookeeper::setDeterministicConnOrder(bool $yesOrNo)

If passed a true value, will make the client connect to quorum peers in the order as specified in the zookeeper_init() call. A false value causes zookeeper_init() to permute the peer endpoints which is good for more even client connection distribution among the quorum peers. ZooKeeper C Client uses false by default.

# Parameters

`yesOrNo`  
Disable/enable quorum endpoint order randomization.

# Return Values

# Errors/Exceptions

This method emits PHP error/warning when parameters count or types are wrong or operation fails.

> [!CAUTION]
> Since version 0.3.0, this method emits `ZookeeperException` and its derivatives.

# See Also

Zookeeper::\_\_construct

Zookeeper::connect

ZookeeperException
