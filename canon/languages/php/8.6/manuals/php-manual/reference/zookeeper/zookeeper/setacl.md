<!-- Source: PHP Documentation, php/doc-en, reference/zookeeper/zookeeper/setacl.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Zookeeper::setAcl

Sets the acl associated with a node synchronously

# Description

    bool Zookeeper::setAcl(string $path, int $version, array $acl)

# Parameters

`path`  
The name of the node. Expressed as a file name with slashes separating ancestors of the node.

`version`  
The expected version of the path.

`acl`  
The acl to be set on the path.

# Return Values

# Errors/Exceptions

This method emits PHP error/warning when parameters count or types are wrong or fail to set ACL for a node.

> [!CAUTION]
> Since version 0.3.0, this method emits `ZookeeperException` and its derivatives.

# Examples

<div id="zookeeper.setacl.example.basic" class="example">

<div class="title">

Zookeeper::setAcl example

</div>

Set ACL for a node.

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

Zookeeper::getAcl

ZooKeeper Permissions

ZookeeperException
