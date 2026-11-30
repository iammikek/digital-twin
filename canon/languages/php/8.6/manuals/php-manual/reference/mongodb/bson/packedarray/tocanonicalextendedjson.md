<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/bson/packedarray/tocanonicalextendedjson.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\BSON\PackedArray::toCanonicalExtendedJSON

Returns the Canonical Extended JSON representation of the BSON array

# Description

    string MongoDB\BSON\PackedArray::toCanonicalExtendedJSON()

Converts the BSON array to its [Canonical Extended JSON](https://github.com/mongodb/specifications/blob/master/source/extended-json/extended-json.md#canonical-extended-json-example) representation. The canonical format prefers type fidelity at the expense of concise output and is most suited for producing output that can be converted back to BSON without any loss of type information (e.g. numeric types will remain differentiated).

# Parameters

# Return Values

Returns a string containing the [Canonical Extended JSON](https://github.com/mongodb/specifications/blob/master/source/extended-json/extended-json.md#canonical-extended-json-example) representation of the BSON array.

# Examples

<div class="example">

<div class="title">

MongoDB\BSON\PackedArray::toCanonicalExtendedJSON example

</div>

```
    
<?php

$array = [
    'foo',
    123,
    4294967295,
    new MongoDB\BSON\ObjectId('56315a7c6118fd1b920270b1'),
];

$packedArray = MongoDB\BSON\PackedArray::fromPHP($array);
echo $packedArray->toCanonicalExtendedJSON(), "\n";

?>

   
```

        
    [ "foo", { "$numberInt" : "123" }, { "$numberLong" : "4294967295" }, { "$oid" : "56315a7c6118fd1b920270b1" } ]

       

</div>

# See Also

MongoDB\BSON\PackedArray::fromJSON

MongoDB\BSON\PackedArray::toRelaxedExtendedJSON

MongoDB\BSON\toCanonicalExtendedJSON

Extended JSON Specification

BSON Types
