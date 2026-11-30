<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/clientencryption/rewrapmanydatakey.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\ClientEncryption::rewrapManyDataKey

Rewraps data keys

# Description

    object MongoDB\Driver\ClientEncryption::rewrapManyDataKey(array $filter, [array $options = null])

Rewraps (i.e. decrypts and re-encrypts) zero or more data keys in the key vault collection that match the given `filter`.

If the `"provider"` option is not specified, matching data keys will be rewrapped with their current KMS provider. Otherwise, matching data keys will be re-encrypted according to the specified `"provider"` and `"masterKey"` options.

# Parameters

`options`  
<table>
<caption>RewrapManyDataKey options</caption>
<thead>
<tr>
<th>Option</th>
<th>Type</th>
<th>Description</th>
</tr>
</thead>
<tbody>
<tr>
<td>provider</td>
<td><code>string</code></td>
<td><p>The KMS provider (e.g. <code>"local"</code>, <code>"aws"</code>) that will be used to re-encrypt the matched data keys.</p>
<p>If a KMS provider is not specified, matched data keys will be re-encrypted with their current KMS provider.</p></td>
</tr>
<tr>
<td>masterKey</td>
<td><code>array</code></td>
<td><p>The masterKey identifies a KMS-specific key used to encrypt the new data key. This option should not be specified without the <code>"provider"</code> option. This option is required if <code>"provider"</code> is specified and not <code>"local"</code>.</p></td>
</tr>
</tbody>
</table>

# Return Values

Returns an object, which will have an optional `bulkWriteResult` property containing the result of the internal `bulkWrite` operation as an object. If no data keys matched the filter or the write was unacknowledged, the `bulkWriteResult` property will be `null`.

# Errors/Exceptions

Throws

MongoDB\Driver\Exception\EncryptionException

if an error occurs while decrypting or re-encrypting a data key.

Throws

MongoDB\Driver\Exception\RuntimeException

on other errors.

# Changelog

| Version | Description |
|----|----|
| PECL mongodb 1.20.0 | Added `"delegated"` to the KMIP provider masterKey options. |
