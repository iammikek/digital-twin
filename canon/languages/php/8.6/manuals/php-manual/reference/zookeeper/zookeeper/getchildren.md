<!-- Source: PHP Documentation, php/doc-en, reference/zookeeper/zookeeper/getchildren.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Zookeeper::getChildren

Lists the children of a node synchronously

# Description

    array Zookeeper::getChildren(string $path, [callable $watcher_cb = null])

# Parameters

`path`  
The name of the node. Expressed as a file name with slashes separating ancestors of the node.

`watcher_cb`  
If nonzero, a watch will be set at the server to notify the client if the node changes.

# Return Values

Returns an array with children paths on success, and false on failure.

# Errors/Exceptions

This method emits PHP error/warning when parameters count or types are wrong or fail to list children of a node.

> [!CAUTION]
> Since version 0.3.0, this method emits `ZookeeperException` and its derivatives.

# Examples

<div id="zookeeper.getchildren.example.basic" class="example">

<div class="title">

Zookeeper::getChildren example

</div>

Lists children of a node.

```
<?php

$zookeeper = new Zookeeper('localhost:2181');
$path = '/zookeeper';
$r = $zookeeper->getchildren($path);

if ($r) {
    var_dump($r);
} else {
    echo 'ERR';
}

?>

   
```

    array(1) {
      [0]=>
      string(6) "config"
    }

       

</div>

# See Also

Zookeeper::create

Zookeeper::delete

ZookeeperException
