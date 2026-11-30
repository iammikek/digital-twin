<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/functions/bson/fromjson.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\BSON\fromJSON

Returns the BSON representation of a JSON value

> [!WARNING]
> This function has been *DEPRECATED* as of extension version 1.20.0 and was removed in 2.0. Applications should use MongoDB\BSON\Document::fromJSON instead.

# Description

    string MongoDB\BSON\fromJSON(string $json)

Converts an [extended JSON](https://www.mongodb.com/docs/manual/reference/mongodb-extended-json/) string to its BSON representation.

# Parameters

`json` (`string`)  
JSON value to be converted.

# Return Values

The serialized BSON document as a binary string.

# Errors/Exceptions

Throws

MongoDB\Driver\Exception\UnexpectedValueException

if the JSON value cannot be converted to BSON (e.g. due to a syntax error).

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`MongoDB\BSON\fromJSON` example

</div>

```
<?php

$json = '{ "_id": { "$oid": "563143b280d2387c91807965" } }';
$bson = MongoDB\BSON\fromJSON($json);
$value = MongoDB\BSON\toPHP($bson);
var_dump($value);

?>

   
```

    object(stdClass)#2 (1) {
      ["_id"]=>
      object(MongoDB\BSON\ObjectId)#1 (1) {
        ["oid"]=>
        string(24) "563143b280d2387c91807965"
      }
    }

       

</div>

# See Also

MongoDB\BSON\Document::fromJSON

MongoDB\BSON\toJSON

MongoDB Extended JSON

MongoDB BSON
