<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/functions/bson/fromphp.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\BSON\fromPHP

Returns the BSON representation of a PHP value

> [!WARNING]
> This function has been *DEPRECATED* as of extension version 1.20.0 and was removed in 2.0. Applications should use MongoDB\BSON\Document::fromPHP instead.

# Description

    string MongoDB\BSON\fromPHP(array $value)

Serializes a PHP array or object (e.g. document) to its [BSON](https://www.mongodb.com/docs/manual/reference/bson-types/) representation. The returned binary string will describe a BSON document.

# Parameters

`value` (`arrayobject`)  
PHP value to be serialized.

# Return Values

The serialized BSON document as a binary string.

# Errors/Exceptions

Throws

MongoDB\Driver\Exception\UnexpectedValueException

if the PHP value cannot be converted to BSON. Possible reasons include, but are not limited to, encountering an unexpected

MongoDB\BSON\Type

instance or

MongoDB\BSON\Serializable::bsonSerialize

failing to return an

array

or

stdClass

.

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`MongoDB\BSON\fromPHP` example

</div>

```
<?php

$bson = MongoDB\BSON\fromPHP(['foo' => 1]);
echo bin2hex($bson), "\n";

?>

   
```

    0e00000010666f6f000100000000

       

</div>

# See Also

MongoDB\BSON\Document::fromPHP

MongoDB\BSON\toPHP

MongoDB BSON
