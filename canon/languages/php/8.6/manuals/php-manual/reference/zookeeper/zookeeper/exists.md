<!-- Source: PHP Documentation, php/doc-en, reference/zookeeper/zookeeper/exists.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Zookeeper::exists

Checks the existence of a node in zookeeper synchronously

# Description

    array Zookeeper::exists(string $path, [callable $watcher_cb = null])

# Parameters

`path`  
The name of the node. Expressed as a file name with slashes separating ancestors of the node.

`watcher_cb`  
if nonzero, a watch will be set at the server to notify the client if the node changes. The watch will be set even if the node does not

# Return Values

Returns the value of stat for the path if the given node exists, otherwise false.

# Errors/Exceptions

This method emits PHP error/warning when parameters count or types are wrong or fail to check the existence of a node.

> [!CAUTION]
> Since version 0.3.0, this method emits `ZookeeperException` and its derivatives.

# Examples

<div id="zookeeper.exists.example.basic" class="example">

<div class="title">

Zookeeper::exists example

</div>

Check the existence of a node.

```
<?php
$zookeeper = new Zookeeper('localhost:2181');
$path = '/path/to/node';
$r = $zookeeper->exists($path);
if ($r)
  echo 'EXISTS';
else
  echo 'N/A or ERR';
?>

   
```

    EXISTS

       

</div>

# See Also

Zookeeper::get

ZookeeperException
