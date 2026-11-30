<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/bson/unserializable/bsonunserialize.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\BSON\Unserializable::bsonUnserialize

Constructs the object from a BSON array or document

# Description

    void MongoDB\BSON\Unserializable::bsonUnserialize(array $data)

Called during unserialization of the object from BSON. The properties of the BSON array or document will be passed to the method as an `array`.

Remember to check for an \_id property when handling data from a BSON document.

> [!NOTE]
> This method acts as the [constructor](#language.oop5.decon.constructor) of the object. The [\_\_construct()](#object.construct) method will *not* be called after this method.

# Parameters

`data` (`array`)  
Properties within the BSON array or document.

# Return Values

The return value from this method is ignored.

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`MongoDB\BSON\Unserializable::bsonUnserialize` example

</div>

```
<?php

class MyDocument implements MongoDB\BSON\Unserializable
{
    private $data = [];

    function bsonUnserialize(array $data): void
    {
        $this->data = $data;
    }
}

$bson = MongoDB\BSON\Document::fromJSON('{ "foo": "bar" }');

var_dump($bson->toPHP(['root' => 'MyDocument']));

?>

   
```

    object(MyDocument)#1 (1) {
      ["data":"MyDocument":private]=>
      array(1) {
        ["foo"]=>
        string(3) "bar"
      }
    }

       

</div>

# See Also

MongoDB\BSON\Serializable::bsonSerialize

MongoDB\BSON\Persistable
