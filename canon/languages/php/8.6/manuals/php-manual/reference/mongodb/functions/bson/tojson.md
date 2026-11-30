<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/functions/bson/tojson.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\BSON\toJSON

Returns the Legacy Extended JSON representation of a BSON value

> [!WARNING]
> This function has been *DEPRECATED* as of extension version 1.20.0 and was removed in 2.0. Applications should use MongoDB\BSON\Document::toCanonicalExtendedJSON or MongoDB\BSON\Document::toRelaxedExtendedJSON instead.

# Description

    string MongoDB\BSON\toJSON(string $bson)

Converts a BSON string to its [Legacy Extended JSON](https://www.mongodb.com/docs/manual/reference/mongodb-extended-json/) representation.

> [!NOTE]
> There exist several JSON formats for representing BSON. This function implements the "strict mode" defined in [MongoDB Extended JSON](https://www.mongodb.com/docs/manual/reference/mongodb-extended-json/), which has been superseded by the canonical and relaxed formats defined in the [Extended JSON Specification](https://github.com/mongodb/specifications/blob/master/source/extended-json/extended-json.md) and implemented by `MongoDB\BSON\toCanonicalExtendedJSON` and `MongoDB\BSON\toRelaxedExtendedJSON`, respectively.

> [!WARNING]
> [JSON](https://www.json.org/) does not support [`NAN`](#language.types.float.nan) and [`INF`](#function.is-infinite) and MongoDB's Legacy Extended JSON format does not define an alternative representation for these values ([libbson](https://github.com/mongodb/mongo-c-driver/tree/master/src/libbson) will output `nan` and `inf` literals, which may not be parsed as valid JSON). If you are working with BSON that may contain non-finite numbers, please use `MongoDB\BSON\toCanonicalExtendedJSON` or `MongoDB\BSON\toRelaxedExtendedJSON`.

# Parameters

`bson` (`string`)  
BSON value to be converted.

# Return Values

The converted JSON value.

# Errors/Exceptions

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`MongoDB\BSON\toJSON` example

</div>

```
<?php

$documents = [
    [ 'null' => null ],
    [ 'boolean' => true ],
    [ 'string' => 'foo' ],
    [ 'int32' => 123 ],
    [ 'int64' => 4294967295 ],
    [ 'double' => 1.0, ],
    [ 'nan' => NAN ],
    [ 'pos_inf' => INF ],
    [ 'neg_inf' => -INF ],
    [ 'array' => [ 'foo', 'bar' ]],
    [ 'document' => [ 'foo' => 'bar' ]],
    [ 'oid' => new MongoDB\BSON\ObjectId('56315a7c6118fd1b920270b1') ],
    [ 'dec128' => new MongoDB\BSON\Decimal128('1234.5678') ],
    [ 'binary' => new MongoDB\BSON\Binary('foo', MongoDB\BSON\Binary::TYPE_GENERIC) ],
    [ 'date' => new MongoDB\BSON\UTCDateTime(1445990400000) ],
    [ 'timestamp' => new MongoDB\BSON\Timestamp(1234, 5678) ],
    [ 'regex' => new MongoDB\BSON\Regex('pattern', 'i') ],
    [ 'code' => new MongoDB\BSON\Javascript('function() { return 1; }') ],
    [ 'code_ws' => new MongoDB\BSON\Javascript('function() { return a; }', ['a' => 1]) ],
    [ 'minkey' => new MongoDB\BSON\MinKey ],
    [ 'maxkey' => new MongoDB\BSON\MaxKey ],
];

foreach ($documents as $document) {
    $bson = MongoDB\BSON\fromPHP($document);
    echo MongoDB\BSON\toJSON($bson), "\n";
}

?>

   
```

    { "null" : null }
    { "boolean" : true }
    { "string" : "foo" }
    { "int32" : 123 }
    { "int64" : 4294967295 }
    { "double" : 1.0 }
    { "nan" : nan }
    { "pos_inf" : inf }
    { "neg_inf" : -inf }
    { "array" : [ "foo", "bar" ] }
    { "document" : { "foo" : "bar" } }
    { "oid" : { "$oid" : "56315a7c6118fd1b920270b1" } }
    { "dec128" : { "$numberDecimal" : "1234.5678" } }
    { "binary" : { "$binary" : "Zm9v", "$type" : "00" } }
    { "date" : { "$date" : 1445990400000 } }
    { "timestamp" : { "$timestamp" : { "t" : 5678, "i" : 1234 } } }
    { "regex" : { "$regex" : "pattern", "$options" : "i" } }
    { "code" : { "$code" : "function() { return 1; }" } }
    { "code_ws" : { "$code" : "function() { return a; }", "$scope" : { "a" : 1 } } }
    { "minkey" : { "$minKey" : 1 } }
    { "maxkey" : { "$maxKey" : 1 } }

       

</div>

# See Also

MongoDB\BSON\fromJSON

MongoDB\BSON\toCanonicalExtendedJSON

MongoDB\BSON\toRelaxedExtendedJSON

MongoDB Extended JSON

MongoDB BSON
