<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/collectionmodify/patch.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

CollectionModify::patch

Patch document

# Description

    mysql_xdevapi\CollectionModify mysql_xdevapi\CollectionModify::patch(string $document)

Takes a patch object and applies it on one or more documents, and can update multiple document properties.

# Parameters

`document`  
A document with the properties to apply to the matching documents.

# Return Values

A CollectionModify object.

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\CollectionModify::patch` example

</div>

```
<?php

$res = $coll->modify('"Programmatore" IN job')->patch('{"Hobby" : "Programmare"}')->execute();

?>

   
```

</div>
