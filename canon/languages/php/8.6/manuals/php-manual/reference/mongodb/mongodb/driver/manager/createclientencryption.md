<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/manager/createclientencryption.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\Manager::createClientEncryption

Create a new ClientEncryption object

# Description

    MongoDB\Driver\ClientEncryption MongoDB\Driver\Manager::createClientEncryption(array $options)

Constructs a new `MongoDB\Driver\ClientEncryption` object with the specified options.

# Parameters

`options`  
| Option | Type | Description |
|--------|------|-------------|

options

# Return Values

Returns a new `MongoDB\Driver\ClientEncryption` instance.

# Errors/Exceptions

Throws

MongoDB\Driver\Exception\RuntimeException

if the extension was compiled without libmongocrypt support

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
<td>PECL mongodb 1.16.0</td>
<td><p>The AWS KMS provider for client-side encryption now accepts a <code>"sessionToken"</code> option, which can be used to authenticate with temporary AWS credentials.</p>
<p>Added <code>"tlsDisableOCSPEndpointCheck"</code> to the <code>"tlsOptions"</code> option.</p>
<p>If an empty document is specified for the <code>"azure"</code> or <code>"gcp"</code> KMS provider, the driver will attempt to configure the provider using <a href="https://github.com/mongodb/specifications/blob/master/source/client-side-encryption/client-side-encryption.rst#automatic-credentials">Automatic Credentials</a>.</p></td>
</tr>
<tr>
<td>PECL mongodb 1.15.0</td>
<td><p>If an empty document is specified for the <code>"aws"</code> KMS provider, the driver will attempt to configure the provider using <a href="https://github.com/mongodb/specifications/blob/master/source/client-side-encryption/client-side-encryption.rst#automatic-credentials">Automatic Credentials</a>.</p></td>
</tr>
<tr>
<td>PECL mongodb 1.12.0</td>
<td><p>KMIP is now supported as a KMS provider for client-side encryption and may be configured in the <code>"kmsProviders"</code> option.</p>
<p>Added the <code>"tlsOptions"</code> option.</p></td>
</tr>
<tr>
<td>PECL mongodb 1.10.0</td>
<td>Azure and GCP are now supported as KMS providers for client-side encryption and may be configured in the <code>"kmsProviders"</code> option. Base64-encoded strings are now accepted as an alternative to <code>MongoDB\BSON\Binary</code> for options within <code>"kmsProviders"</code>.</td>
</tr>
</tbody>
</table>

# See Also

MongoDB\Driver\ClientEncryption::\_\_construct

Explicit (Manual) Client-Side Field Level Encryption

in the MongoDB manual
