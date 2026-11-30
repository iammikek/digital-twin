<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/readpreference/bsonserialize.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\ReadPreference::bsonSerialize

Returns an object for BSON serialization

# Description

    stdClass MongoDB\Driver\ReadPreference::bsonSerialize()

# Parameters

# Return Values

Returns an object for serializing the ReadPreference as BSON.

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

`MongoDB\Driver\ReadPreference::bsonSerialize` with primary read preference

</div>

```
<?php

$rp = new MongoDB\Driver\ReadPreference(MongoDB\Driver\ReadPreference::PRIMARY);
var_dump($rp->bsonSerialize());

echo "\n", MongoDB\BSON\Document::fromPHP($rp)->toRelaxedExtendedJSON();

?>

   
```

    object(stdClass)#2 (1) {
      ["mode"]=>
      string(7) "primary"
    }

    { "mode" : "primary" }

       

</div>

<div class="example">

<div class="title">

`MongoDB\Driver\ReadPreference::bsonSerialize` with secondary read preference and tag sets

</div>

```
<?php

$rp = new MongoDB\Driver\ReadPreference(
    MongoDB\Driver\ReadPreference::SECONDARY,
    [
        ['dc' => 'ny'],
        ['dc' => 'sf', 'use' => 'reporting'],
        []
    ]
);
var_dump($rp->bsonSerialize());

echo "\n", MongoDB\BSON\Document::fromPHP($rp)->toRelaxedExtendedJSON();

?>

   
```

    object(stdClass)#2 (2) {
      ["mode"]=>
      string(9) "secondary"
      ["tags"]=>
      array(3) {
        [0]=>
        object(stdClass)#1 (1) {
          ["dc"]=>
          string(2) "ny"
        }
        [1]=>
        object(stdClass)#5 (2) {
          ["dc"]=>
          string(2) "sf"
          ["use"]=>
          string(9) "reporting"
        }
        [2]=>
        object(stdClass)#4 (0) {
        }
      }
    }

    { "mode" : "secondary", "tags" : [ { "dc" : "ny" }, { "dc" : "sf", "use" : "reporting" }, {  } ] }

       

</div>

<div class="example">

<div class="title">

`MongoDB\Driver\ReadPreference::bsonSerialize` with secondary read preference and max staleness

</div>

```
<?php

$rp = new MongoDB\Driver\ReadPreference(
    MongoDB\Driver\ReadPreference::SECONDARY,
    null,
    ['maxStalenessSeconds' => 120]
);
var_dump($rp->bsonSerialize());

echo "\n", MongoDB\BSON\Document::fromPHP($rp)->toRelaxedExtendedJSON();

?>

   
```

    object(stdClass)#2 (2) {
      ["mode"]=>
      string(9) "secondary"
      ["maxStalenessSeconds"]=>
      int(120)
    }

    { "mode" : "secondary", "maxStalenessSeconds" : 120 }

       

</div>

# See Also

MongoDB\BSON\Serializable::bsonSerialize

Read Preference reference
