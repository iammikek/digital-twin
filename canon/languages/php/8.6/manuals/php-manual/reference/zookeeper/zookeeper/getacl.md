<!-- Source: PHP Documentation, php/doc-en, reference/zookeeper/zookeeper/getacl.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Zookeeper::getAcl

Gets the acl associated with a node synchronously

# Description

    array Zookeeper::getAcl(string $path)

# Parameters

`path`  
The name of the node. Expressed as a file name with slashes separating ancestors of the node.

# Return Values

Return acl array on success and false on failure.

# Errors/Exceptions

This method emits PHP error/warning when parameters count or types are wrong or fail to get ACL of a node.

> [!CAUTION]
> Since version 0.3.0, this method emits `ZookeeperException` and its derivatives.

# Examples

<div id="zookeeper.getacl.example.basic" class="example">

<div class="title">

Zookeeper::getAcl example

</div>

Get ACL of a node.

```
<?php
$zookeeper = new Zookeeper('localhost:2181');
$aclArray = array(
  array(
    'perms'  => Zookeeper::PERM_ALL,
    'scheme' => 'world',
    'id'     => 'anyone',
  )
);
$path = '/path/to/newnode';
$zookeeper->setAcl($path, $aclArray);

$r = $zookeeper->getAcl($path);
if ($r)
  var_dump($r);
else
  echo 'ERR';
?>

   
```

    array(1) {
      [0]=>
      array(3) {
        ["perms"]=>
        int(31)
        ["scheme"]=>
        string(5) "world"
        ["id"]=>
        string(6) "anyone"
      }
    }

       

</div>

# See Also

Zookeeper::create

Zookeeper::setAcl

ZooKeeper Permissions

ZookeeperException
