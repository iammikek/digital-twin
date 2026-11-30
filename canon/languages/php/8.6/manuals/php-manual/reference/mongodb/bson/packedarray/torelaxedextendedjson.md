<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/bson/packedarray/torelaxedextendedjson.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\BSON\PackedArray::toRelaxedExtendedJSON

Returns the Relaxed Extended JSON representation of the BSON array

# Description

    string MongoDB\BSON\PackedArray::toRelaxedExtendedJSON()

Converts the BSON array to its [Relaxed Extended JSON](https://github.com/mongodb/specifications/blob/master/source/extended-json/extended-json.md#relaxed-extended-json-example) representation. The relaxed format prefers use of JSON type primitives at the expense of type fidelity and is most suited for producing output that can be easily consumed by web APIs and humans.

# Parameters

# Return Values

Returns a string containing the [Relaxed Extended JSON](https://github.com/mongodb/specifications/blob/master/source/extended-json/extended-json.md#relaxed-extended-json-example) representation of the BSON array.

# Examples

<div class="example">

<div class="title">

MongoDB\BSON\PackedArray::toRelaxedExtendedJSON example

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
echo $packedArray->toRelaxedExtendedJSON(), "\n";

?>

   
```

        
    [ "foo", 123, 4294967295, { "$oid" : "56315a7c6118fd1b920270b1" } ]

       

</div>

# See Also

MongoDB\BSON\PackedArray::fromJSON

MongoDB\BSON\PackedArray::toCanonicalExtendedJSON

MongoDB\BSON\toRelaxedExtendedJSON

Extended JSON Specification

BSON Types
