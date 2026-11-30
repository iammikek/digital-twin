<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/collectionmodify/skip.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

CollectionModify::skip

Skip elements

# Description

    mysql_xdevapi\CollectionModify mysql_xdevapi\CollectionModify::skip(int $position)

Skips the first N elements that would otherwise be returned by a find operation. If the number of elements skipped is larger than the size of the result set, then the find operation returns an empty set.

# Parameters

`position`  
Number of elements to skip.

# Return Values

A CollectionModify object to use for further processing.

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\CollectionModify::skip` example

</div>

```
<?php

$coll->modify('age > :age')->sort('age desc')->unset(['age'])->bind(['age' => 20])->limit(4)->skip(1)->execute();

?>

   
```

</div>
