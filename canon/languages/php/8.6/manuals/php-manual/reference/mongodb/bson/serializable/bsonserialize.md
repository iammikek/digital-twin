<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/bson/serializable/bsonserialize.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\BSON\Serializable::bsonSerialize

Provides an array or document to serialize as BSON

# Description

    array MongoDB\BSON\Serializable::bsonSerialize()

Called during serialization of the object to BSON. The method must return an `array`, `stdClass`, `MongoDB\BSON\Document`, or `MongoDB\BSON\PackedArray`.

Root documents (e.g. a MongoDB\BSON\Serializable passed to MongoDB\BSON\Document::fromPHP) will always be serialized as a BSON document. For field values, associative arrays and `stdClass` instances will be serialized as a BSON document and sequential arrays (i.e. sequential, numeric indexes starting at `0`) will be serialized as a BSON array.

Users are encouraged to include an \_id property (e.g. a `MongoDB\BSON\ObjectId` initialized in the constructor) when returning data for a BSON root document. In the absence of an \_id property, the extension or server will generate a `MongoDB\BSON\ObjectId` for insert or upsert operations, respectively.

# Parameters

# Return Values

An `array`, `stdClass`, `MongoDB\BSON\Document`, or `MongoDB\BSON\PackedArray` to be serialized as a BSON array or document.

# Changelog

<table>
<thead>
<tr>
<th>Version</th>
<th>Description</th>
</tr>
</thead>
<tbody>
<tr>
<td>PECL mongodb 1.17.0</td>
<td><p>The return type was changed from <code>arrayobject</code>. Instead of <code>object</code>, the return type now specifies <code>stdClass</code>. Classes that implement this interface must be changed to no longer declare an <code>object</code> return type. As the return type is tentative, a deprecation warning is emitted on PHP 8.1 and newer.</p>
<p>In addition to the changes above, the extension now also supports returning instances of <code>MongoDB\BSON\Document</code> and <code>MongoDB\BSON\PackedArray</code>. Please note that any <code>MongoDB\BSON\PackedArray</code> instances returned are silently converted to objects when stored as root documents. They are stored as arrays when used as an embedded field value.</p></td>
</tr>
</tbody>
</table>

# Examples

<div class="example">

<div class="title">

`MongoDB\BSON\Serializable::bsonSerialize` returning an associative array for root document

</div>

```
<?php

class MyDocument implements MongoDB\BSON\Serializable
{
    private $id;

    function __construct()
    {
        $this->id = new MongoDB\BSON\ObjectId;
    }

    function bsonSerialize(): array
    {
        return ['_id' => $this->id, 'foo' => 'bar'];
    }
}

echo MongoDB\BSON\Document::fromPHP(new MyDocument)->toRelaxedExtendedJSON(), "\n";

?>

   
```

    { "_id" : { "$oid" : "56cccdcada14d8755a58c591" }, "foo" : "bar" }

       

</div>

<div class="example">

<div class="title">

`MongoDB\BSON\Serializable::bsonSerialize` returning a sequential array for root document

</div>

```
<?php

class MyArray implements MongoDB\BSON\Serializable
{
    function bsonSerialize(): array
    {
        return [1, 2, 3];
    }
}

echo MongoDB\BSON\Document::fromPHP(new MyArray)->toRelaxedExtendedJSON(), "\n";

?>

   
```

    { "0" : 1, "1" : 2, "2" : 3 }

       

</div>

<div class="example">

<div class="title">

`MongoDB\BSON\Serializable::bsonSerialize` returning an associative array for document field

</div>

```
<?php

class MyDocument implements MongoDB\BSON\Serializable
{
    function bsonSerialize(): array
    {
        return ['foo' => 'bar'];
    }
}

$value = ['document' => new MyDocument];

echo MongoDB\BSON\Document::fromPHP($value)->toRelaxedExtendedJSON(), "\n";

?>

   
```

    { "document" : { "foo" : "bar" } }

       

</div>

<div class="example">

<div class="title">

`MongoDB\BSON\Serializable::bsonSerialize` returning a sequential array for document field

</div>

```
<?php

class MyArray implements MongoDB\BSON\Serializable
{
    function bsonSerialize(): array
    {
        return [1, 2, 3];
    }
}

$value = ['array' => new MyArray];

echo MongoDB\BSON\Document::fromPHP($value)->toRelaxedExtendedJSON(), "\n";

?>

   
```

    { "array" : [ 1, 2, 3 ] }

       

</div>

# See Also

MongoDB\BSON\Unserializable::bsonUnserialize

MongoDB\BSON\Persistable
