<!-- Source: PHP Documentation, php/doc-en, reference/pdo_pgsql/pdo/pgsql/lobunlink.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Pdo\Pgsql::lobUnlink

Deletes the large object

# Description

    bool Pdo\Pgsql::lobUnlink(string $oid)

Deletes a large object from the database identified by OID.

# Parameters

`oid`  
A large object identifier.

# Return Values

# Examples

<div id="pdo-pgsql.lobunlink.example.basic" class="example">

<div class="title">

Pdo\Pgsql::lobUnlink example

</div>

This example unlinks a large object from the database before deleting the row that references it. It uses the blobs table from the Pdo\Pgsql::lobCreate and Pdo\Pgsql::lobOpen examples.

```
<?php
$db = new Pdo\Pgsql('pgsql:dbname=test host=localhost', $user, $pass);
$db->setAttribute(PDO::ATTR_ERRMODE, PDO::ERRMODE_EXCEPTION);
$db->beginTransaction();
$db->lobUnlink($oid);
$stmt = $db->prepare("DELETE FROM BLOBS where ident = ?");
$stmt->execute([$some_id]);
$db->commit();
?>

   
```

</div>

# See Also

Pdo\Pgsql::lobCreate

Pdo\Pgsql::lobOpen

pg_lo_create

pg_lo_open
