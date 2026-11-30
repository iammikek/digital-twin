<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/bson/persistable/bsonserialize.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\BSON\Persistable::bsonSerialize

Provides an array or document to serialize as BSON

# Description

    array MongoDB\BSON\Persistable::bsonSerialize()

Called during serialization of the object to BSON. The method must return an `array`, `stdClass`, or `MongoDB\BSON\Document`.

The return value will always be serialized as a BSON document. The serialized document will include a field containing the class name of the object. For this reason, it is not possible to return a `MongoDB\BSON\PackedArray` instance in this method.

Users are encouraged to include an \_id property (e.g. a `MongoDB\BSON\ObjectId` initialized in the constructor) when returning data for a BSON root document. In the absence of an \_id property, the extension or server will generate a `MongoDB\BSON\ObjectId` for insert or upsert operations, respectively.

# Parameters

# Return Values

An `array`, `stdClass`, or `MongoDB\BSON\Document` to be serialized as a BSON document.

# Changelog

| Version | Description |
|----|----|
| PECL mongodb 1.17.0 | This method may now also return `MongoDB\BSON\Document` instances in addition to `array` and `stdClass`. |

# See Also

MongoDB\BSON\Serializable::bsonSerialize

MongoDB\BSON\Unserializable::bsonUnserialize

MongoDB\BSON\Persistable
