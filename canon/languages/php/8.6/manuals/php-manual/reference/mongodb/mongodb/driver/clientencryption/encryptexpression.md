<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/clientencryption/encryptexpression.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\ClientEncryption::encryptExpression

Encrypts a match or aggregate expression

# Description

    object MongoDB\Driver\ClientEncryption::encryptExpression(array $expr, [array $options = null])

Encrypts a match or aggregate expression to query a range index.

To query with a range encrypted payload, the `MongoDB\Driver\Manager` must be configured with the `"autoEncryption"` driver option. The `"bypassQueryAnalysis"` auto encryption option may be `true`. The `"bypassAutoEncryption"` auto encryption option must be `false`.

> [!NOTE]
> The extension does not yet support range queries for Decimal128 BSON field types.

# Parameters

`expr`  
The match or aggregate expression to be encrypted. Expressions must use at least one of the `$gt`, `$gte`, `$lt`, or `$lte` operators. A top-level `$and` operator is required, even if only a single comparison operator is used.

An example of a supported match expression (applies to queries and the `$match` aggregation stage) is as follows:

```
[
    '$and' => [
        [ '<field>' => [ '$gt'  => '<value1>' ] ],
        [ '<field>' => [ '$lte' => '<value2>' ] ],
    ],
]

     
```

An example of a supported aggregate expression is as follows:

```
[
    '$and' => [
        [ '$gte' => [ '<fieldPath>', '<value1>' ] ],
        [ '$lt'  => [ '<fieldPath>', '<value2>' ] ],
    ],
]

     
```

# Return Values

Returns the encrypted expression as an object.

# Errors/Exceptions

Throws

MongoDB\Driver\Exception\EncryptionException

if an error occurs while encrypting the expression

# Changelog

| Version | Description |
|----|----|
| PECL mongodb 1.20.0 | Added the `"trimFactor"` range option. The `"sparsity"` range option is now optional. |

# See Also

MongoDB\Driver\Manager::\_\_construct

MongoDB\Driver\ClientEncryption::encrypt
